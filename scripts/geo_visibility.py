#!/usr/bin/env python3
"""
geo_visibility.py — deterministic scoring engine for AI-answer-engine visibility.

Pinpoint's GEO visibility checker feeds *observations* (one per topic × engine)
into this script. An observation is either a real answer-engine response (pasted
by the user or returned by the Perplexity API) or a live web-search "grounding
proxy" (the domains that surface for the BOFU query — what an LLM would likely
see and cite). This script detects brand mentions and citations, approximates
prominence rank vs. competitors, scores each topic, rolls up a program-level
visibility score and share-of-voice, snapshots the result, and diffs against the
previous snapshot so you can see movement over time.

Detection (mention / citation / competitor) is deterministic. Recommendation
sentiment is NOT guessed here — the agent supplies an optional `brand_recommended`
boolean from its own reading of the answer. Nothing is fabricated: if a signal
isn't present it is reported as absent, not inferred.

Usage:
  python3 geo_visibility.py --input observations.json [--label weekly] [--json-only]
  python3 geo_visibility.py --input observations.json --no-save   # score without snapshotting
  cat observations.json | python3 geo_visibility.py --input -

Input JSON shape:
{
  "domain": "acme.com",
  "brand_terms": ["Acme", "AcmeSchedule"],          # names as written in prose
  "brand_domains": ["acme.com"],                     # optional; defaults to [domain]
  "competitors": ["Deputy", "When I Work", "Homebase"],
  "competitor_domains": {"Deputy": "deputy.com"},    # optional, improves citation detection
  "observations": [
    {
      "topic": "best employee scheduling software for restaurants",
      "engine": "perplexity",                        # perplexity|chatgpt|gemini|ai_overviews|web_proxy
      "method": "api",                               # paste|api|web_proxy
      "answer_text": "For restaurants, top picks are Deputy, Homebase, and Acme ...",
      "cited_domains": ["deputy.com", "homebase.com", "acme.com"],  # ordered; hosts or URLs
      "brand_recommended": true                      # OPTIONAL, agent's judgment; omit if unsure
    }
  ]
}
"""

import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone
from urllib.parse import urlparse

STATE_DIR = os.path.expanduser("~/.pinpoint/geo/visibility")

ENGINES = {"perplexity", "chatgpt", "gemini", "ai_overviews", "web_proxy"}
METHODS = {"paste", "api", "web_proxy"}


# ----------------------------- helpers -----------------------------

def norm_host(value: str) -> str:
    """Normalize a URL or bare host to a lowercase registrable-ish host (no www)."""
    if not value:
        return ""
    v = value.strip().lower()
    if "://" in v:
        v = urlparse(v).netloc or v
    else:
        v = v.split("/")[0]
    if v.startswith("www."):
        v = v[4:]
    return v


def host_matches(cited: str, target: str) -> bool:
    """True if a cited host is, or is a subdomain of, the target host."""
    c, t = norm_host(cited), norm_host(target)
    if not c or not t:
        return False
    return c == t or c.endswith("." + t) or t.endswith("." + c)


def term_pattern(term: str) -> re.Pattern:
    """Word-ish boundary match for a brand/competitor name (handles spaces)."""
    esc = re.escape(term.strip().lower())
    return re.compile(r"(?<![a-z0-9])" + esc + r"(?![a-z0-9])")


def first_index(text_lc: str, terms) -> int:
    """Earliest character index at which any of `terms` appears; -1 if none."""
    best = -1
    for t in terms:
        m = term_pattern(t).search(text_lc)
        if m and (best == -1 or m.start() < best):
            best = m.start()
    return best


# ----------------------------- scoring -----------------------------

def score_observation(obs, cfg):
    """Return a dict of per-observation signals + a 0-100 visibility score."""
    text = obs.get("answer_text", "") or ""
    text_lc = text.lower()
    cited = obs.get("cited_domains", []) or []

    brand_terms = cfg["brand_terms"]
    brand_domains = cfg["brand_domains"]
    competitors = cfg["competitors"]
    competitor_domains = cfg["competitor_domains"]

    # --- mention (prose) ---
    brand_in_text = first_index(text_lc, brand_terms) if brand_terms else -1
    brand_mentioned = brand_in_text != -1

    # --- citation (sources) ---
    brand_cited = any(host_matches(c, bd) for c in cited for bd in brand_domains)
    cited_position = None
    for i, c in enumerate(cited):
        if any(host_matches(c, bd) for bd in brand_domains):
            cited_position = i + 1
            break

    # --- competitor presence (prose or citation) ---
    comps_present = []
    for comp in competitors:
        idx = first_index(text_lc, [comp])
        comp_dom = competitor_domains.get(comp)
        cited_comp = comp_dom and any(host_matches(c, comp_dom) for c in cited)
        if idx != -1 or cited_comp:
            comps_present.append({"name": comp, "text_index": idx, "cited": bool(cited_comp)})

    brand_present = brand_mentioned or brand_cited

    # --- prominence rank (competitor-relative, from prose) ---
    rank = None
    if brand_mentioned:
        ahead = sum(1 for c in comps_present if c["text_index"] != -1 and c["text_index"] < brand_in_text)
        rank = ahead + 1
    elif brand_cited and cited_position is not None:
        # fall back to position among cited sources
        rank = cited_position

    # --- score ---
    if not brand_present:
        base = 0
    elif brand_cited and brand_mentioned:
        base = 85
    elif brand_cited:
        base = 75
    else:  # mentioned only
        base = 50
    rank_bonus = {1: 15, 2: 9, 3: 4}.get(rank, 0) if rank else 0
    rec = obs.get("brand_recommended")
    rec_bonus = 0
    if brand_present and rec is True:
        rec_bonus = 5
    score = min(100, base + rank_bonus + rec_bonus) if brand_present else 0

    return {
        "topic": obs.get("topic", "(untitled)"),
        "engine": obs.get("engine", "unknown"),
        "method": obs.get("method", "unknown"),
        "brand_mentioned": brand_mentioned,
        "brand_cited": brand_cited,
        "cited_position": cited_position,
        "rank": rank,
        "brand_recommended": rec,
        "competitors_present": [c["name"] for c in comps_present],
        "score": score,
    }


def aggregate(scored, cfg):
    """Roll observation scores up to topic and program level."""
    topics = {}
    for s in scored:
        topics.setdefault(s["topic"], []).append(s)

    topic_rows = []
    for topic, obs_list in topics.items():
        avg = round(sum(o["score"] for o in obs_list) / len(obs_list), 1)
        mentioned = any(o["brand_mentioned"] or o["brand_cited"] for o in obs_list)
        cited = any(o["brand_cited"] for o in obs_list)
        # share of voice across this topic's observations
        brand_hits = sum(1 for o in obs_list if o["brand_mentioned"] or o["brand_cited"])
        comp_hits = sum(len(o["competitors_present"]) for o in obs_list)
        total = brand_hits + comp_hits
        sov = round(100 * brand_hits / total, 1) if total else 0.0
        best_rank = min([o["rank"] for o in obs_list if o["rank"]], default=None)
        topic_rows.append({
            "topic": topic,
            "score": avg,
            "present": mentioned,
            "cited": cited,
            "best_rank": best_rank,
            "share_of_voice": sov,
            "engines": sorted({o["engine"] for o in obs_list}),
            "observations": obs_list,
        })

    topic_rows.sort(key=lambda r: r["score"], reverse=True)

    n = len(topic_rows)
    program = {
        "overall_visibility": round(sum(r["score"] for r in topic_rows) / n, 1) if n else 0.0,
        "coverage_pct": round(100 * sum(1 for r in topic_rows if r["present"]) / n, 1) if n else 0.0,
        "cited_pct": round(100 * sum(1 for r in topic_rows if r["cited"]) / n, 1) if n else 0.0,
        "avg_share_of_voice": round(sum(r["share_of_voice"] for r in topic_rows) / n, 1) if n else 0.0,
        "topics_tracked": n,
        "observations": len(scored),
    }
    return topic_rows, program


# ----------------------------- snapshots -----------------------------

def latest_prior_snapshot(domain):
    d = os.path.join(STATE_DIR, domain)
    files = sorted(glob.glob(os.path.join(d, "*.json")))
    if not files:
        return None
    try:
        return json.load(open(files[-1]))
    except Exception:
        return None


def save_snapshot(domain, payload, label):
    d = os.path.join(STATE_DIR, domain)
    os.makedirs(d, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
    name = f"{stamp}{('_' + label) if label else ''}.json"
    path = os.path.join(d, name)
    json.dump(payload, open(path, "w"), indent=2)
    return path


def diff_topics(current_rows, prior):
    if not prior:
        return None
    prior_scores = {t["topic"]: t["score"] for t in prior.get("topics", [])}
    deltas = []
    for r in current_rows:
        if r["topic"] in prior_scores:
            deltas.append({"topic": r["topic"], "now": r["score"],
                           "was": prior_scores[r["topic"]],
                           "delta": round(r["score"] - prior_scores[r["topic"]], 1)})
    return {
        "prior_overall": prior.get("program", {}).get("overall_visibility"),
        "topic_deltas": sorted(deltas, key=lambda d: d["delta"]),
    }


# ----------------------------- rendering -----------------------------

def render(topic_rows, program, diff):
    out = []
    out.append("AI VISIBILITY SCORECARD")
    out.append("=" * 60)
    out.append(f"Overall visibility : {program['overall_visibility']}/100")
    out.append(f"Coverage (present) : {program['coverage_pct']}% of topics")
    out.append(f"Cited              : {program['cited_pct']}% of topics")
    out.append(f"Avg share-of-voice : {program['avg_share_of_voice']}%")
    out.append(f"Topics / obs       : {program['topics_tracked']} / {program['observations']}")
    if diff and diff.get("prior_overall") is not None:
        arrow = "▲" if program["overall_visibility"] >= diff["prior_overall"] else "▼"
        out.append(f"Prior overall      : {diff['prior_overall']} {arrow}")
    out.append("")
    out.append(f"{'Topic':<44}{'Score':>6}{'Cited':>7}{'Rank':>6}{'SOV%':>7}")
    out.append("-" * 70)
    for r in topic_rows:
        topic = (r["topic"][:41] + "…") if len(r["topic"]) > 42 else r["topic"]
        rank = str(r["best_rank"]) if r["best_rank"] else "-"
        cited = "yes" if r["cited"] else ("seen" if r["present"] else "no")
        out.append(f"{topic:<44}{r['score']:>6}{cited:>7}{rank:>6}{r['share_of_voice']:>7}")
    if diff and diff.get("topic_deltas"):
        movers = [d for d in diff["topic_deltas"] if d["delta"] != 0]
        if movers:
            out.append("")
            out.append("MOVEMENT SINCE LAST CHECK")
            out.append("-" * 40)
            for d in movers:
                sign = "+" if d["delta"] > 0 else ""
                out.append(f"  {sign}{d['delta']:>5}  {d['topic']}  ({d['was']}→{d['now']})")
    return "\n".join(out)


# ----------------------------- main -----------------------------

def main():
    ap = argparse.ArgumentParser(description="Score AI-answer-engine visibility from observations.")
    ap.add_argument("--input", required=True, help="Path to observations JSON, or '-' for stdin.")
    ap.add_argument("--label", default="", help="Optional label for the snapshot (e.g. 'weekly').")
    ap.add_argument("--no-save", action="store_true", help="Score without writing a snapshot.")
    ap.add_argument("--json-only", action="store_true", help="Emit JSON only (no text scorecard).")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input).read()
    data = json.loads(raw)

    domain = norm_host(data.get("domain", "")) or data.get("domain", "")
    if not domain:
        sys.exit("ERROR: input must include 'domain'.")
    cfg = {
        "brand_terms": data.get("brand_terms", []),
        "brand_domains": [norm_host(d) for d in (data.get("brand_domains") or [domain])],
        "competitors": data.get("competitors", []),
        "competitor_domains": {k: norm_host(v) for k, v in (data.get("competitor_domains") or {}).items()},
    }
    observations = data.get("observations", [])
    if not observations:
        sys.exit("ERROR: input has no 'observations'.")

    # validate engines/methods softly
    for o in observations:
        if o.get("engine") not in ENGINES:
            print(f"WARN: unknown engine '{o.get('engine')}' for topic '{o.get('topic')}'", file=sys.stderr)

    scored = [score_observation(o, cfg) for o in observations]
    topic_rows, program = aggregate(scored, cfg)

    prior = latest_prior_snapshot(domain)
    diff = diff_topics(topic_rows, prior)

    payload = {
        "domain": domain,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "label": args.label,
        "program": program,
        "topics": [{k: v for k, v in r.items() if k != "observations"} | {"observations": r["observations"]}
                   for r in topic_rows],
        "diff": diff,
    }

    saved_path = None
    if not args.no_save:
        saved_path = save_snapshot(domain, payload, args.label)
        payload["snapshot_path"] = saved_path

    if args.json_only:
        print(json.dumps(payload, indent=2))
    else:
        print(render(topic_rows, program, diff))
        if saved_path:
            print(f"\nSnapshot saved: {saved_path}")


if __name__ == "__main__":
    main()
