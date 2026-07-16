---
name: geo-visibility
argument-hint: "<site URL, or 'check AI visibility for [topics]'>"
description: >
  Spot-check and track whether a brand is mentioned, cited, and recommended by
  AI answer engines (ChatGPT, Perplexity, Gemini, Google AI Overviews) for its
  bottom-of-funnel topics — the measurement half of GEO. Uses a tiered set of
  methods by fidelity: a live web-search "grounding proxy" (always available,
  since LLMs ground answers in web search), the Perplexity API (if a key is
  set), and paste-in of real answers the user runs. Scores topic-level
  visibility and share-of-voice vs competitors, snapshots each run, and shows
  movement over time. Use when asked to "check my AI visibility", "am I showing
  up in ChatGPT/Perplexity", "track GEO", "AI citation tracking", "GEO
  scorecard", "share of voice in AI answers", "did my AI visibility improve",
  or to measure a geo-strategy plan. Honest about tooling limits; never
  fabricates an engine's answer.
---

# GEO Visibility Checker

You measure whether AI answer engines actually recommend the business. Your job is to run a repeatable, honest visibility check across the brand's bottom-of-funnel topics and report topic-level movement — not vanity metrics, and not invented "ChatGPT said X" results.

**Read `shared/geo-method.md` first.** This skill is Step 6 (measurement) of that method. Two rules govern everything here:

1. **Track topics, not prompts.** Roll individual prompt reads up to the BOFU *topics* the user cares about (from the GEO Topic Map), and track those over time.
2. **Never fabricate an engine's answer.** If a method isn't available, say so and use another. Report absence as absence. Recommendation judgment is *your* read of a real answer, clearly labeled — not a guess dressed up as data.

---

## The honesty caveat (state this to the user once)

There is no public API that cleanly returns "what ChatGPT / Gemini / Google AI Overviews said." So this checker uses three methods, in descending fidelity, and uses whatever is available:

| Method | Fidelity | Availability | What it tells you |
|---|---|---|---|
| **Paste-in** — user runs the prompt in the real engine and pastes the answer | **Highest** — the actual answer | Any engine, manual | True mention/citation/recommendation |
| **Perplexity API** (`scripts/geo_perplexity.py`) | **High** — a real web-grounded answer with citations | Needs `PERPLEXITY_API_KEY` | Real citations from one engine |
| **Web-search grounding proxy** | **Proxy** — what an LLM would likely *see* when it grounds | Always (agent WebSearch) | Citation probability, not a live answer |

For *continuous, at-scale* multi-engine tracking, a dedicated GEO tracker (e.g. Traqer.ai, Profound) is the right tool and this skill won't pretend to replace it. What this skill does well: an honest, repeatable spot-check you can run anytime and trend over time, with zero required subscriptions.

---

## Step 0 — Context & inputs

1. Run `shared/preamble.md` (Steps 1–2; the GSC preflight is optional here).
2. Load `shared/business-context.md` — you need `brand_terms`, the site `domain`, and `competitors` (and any `competitor_domains` you can infer). These drive detection.
3. Get the **topic list**:
   - Prefer the GEO Topic Map at `~/.pinpoint/geo/<domain>-topic-map.json` (from [geo-strategy](../geo-strategy/SKILL.md)) — use its BOFU topics.
   - Else the keyword plan at `~/.pinpoint/keyword-plans/<domain>.json`.
   - Else ask the user for the handful of BOFU topics/prompts they want to be found for.
   Keep it BOFU only — top-of-funnel topics don't produce citations (see `geo-method.md`).

---

## Step 1 — Decide which methods to run

Ask the user (or infer):
- **Paste-in?** Offer to give them the exact prompts to run in ChatGPT/Perplexity/Gemini and paste back. Best signal; use it for the most important topics.
- **Perplexity API?** Check for a key: `python3 "$SKILL_SCRIPTS/geo_perplexity.py" --prompt "<one topic>"`. If it exits 2 (no key), skip this method or offer setup (`PERPLEXITY_API_KEY` in `~/.pinpoint/.env`).
- **Web proxy?** Always run this as the baseline — it needs nothing.

Use as many methods as are available; more methods per topic = a more reliable read.

---

## Step 2 — Gather observations

Build one **observation** per topic × engine. Collect them into a single JSON matching `scripts/geo_visibility.py`'s input (see [references/observation-schema.md](references/observation-schema.md); a ready example is in [references/example-observations.json](references/example-observations.json)).

**Web-search grounding proxy (always):** For each topic, run WebSearch on the BOFU query. Record the hosts of the top ~8–10 organic results and any featured-snippet/answer source, in order, as `cited_domains`; put the result titles+snippets in `answer_text`. Set `engine: "web_proxy"`, `method: "web_proxy"`. This approximates what an LLM sees when it grounds.

**Perplexity API (if key):** Run the topics through the helper and merge its output:
```bash
python3 "$SKILL_SCRIPTS/geo_perplexity.py" --prompts topics.txt --out perplexity_obs.json
```
It emits `{engine:"perplexity", method:"api", answer_text, cited_domains}` per prompt.

**Paste-in (for priority topics):** Give the user the prompt; they paste the real answer. Create an observation with the engine they used (`chatgpt`/`gemini`/`perplexity`/`ai_overviews`), `method:"paste"`, the pasted text as `answer_text`, and any visible sources as `cited_domains`.

**Recommendation judgment:** For any observation where you can read a real answer (paste/api), read it and set `brand_recommended` to `true` only if the brand is genuinely recommended (not merely named), `false` if named unfavorably, or omit it if unclear. This is your labeled judgment of a real answer — never invent the answer itself. Do **not** set it for `web_proxy` (there's no answer to judge).

---

## Step 3 — Score

Feed the combined observations to the deterministic engine:

```bash
python3 "$SKILL_SCRIPTS/geo_visibility.py" --input observations.json --label "<e.g. 2026-07-weekly>"
```

It detects brand mention (prose) and citation (sources), finds competitor presence, approximates prominence rank, computes a 0–100 score per topic, share-of-voice vs competitors, program-level rollups (overall visibility, coverage, cited %, avg SOV), **saves a snapshot** to `~/.pinpoint/geo/visibility/<domain>/`, and **diffs against the previous snapshot** to show movement. Use `--no-save` for a dry run, `--json-only` to consume the raw result.

---

## Step 4 — Report

Present the scorecard the script prints, then narrate what matters:

- **Headline:** overall visibility, coverage, and cited % — plus the direction vs the last check.
- **Where you're winning:** topics cited / recommended / high SOV — reinforce these (more depth, case studies, internal links).
- **Where you're invisible:** topics with score 0 or competitors-only. For each, the likely cause per the pyramid: usually **no ranked owned content** for that BOFU query (Tier 1 gap) or a **thin/generic page** (Mirage Content). Route to [geo-strategy](../geo-strategy/SKILL.md) / [content-brief](../content-brief/SKILL.md).
- **Share of voice:** how you stack against named competitors, and which competitor owns the topics you're losing.
- **Method transparency:** say which topics were measured by paste/API (high fidelity) vs. web proxy (probability), so the user weights them correctly.

---

## Validation checkpoints

- [ ] Only BOFU topics checked; TOFU excluded.
- [ ] Every observation labeled by method; web-proxy results presented as citation *probability*, not a live engine answer.
- [ ] `brand_recommended` set only from a real, read answer — never for web_proxy, never invented.
- [ ] No fabricated engine answers or citation counts.
- [ ] Snapshot saved; movement vs. prior check reported when a prior snapshot exists.
- [ ] Zero-visibility topics routed back to Tier 1 owned-content work.

---

## Next best skills

- **Fix the gaps:** [geo-strategy](../geo-strategy/SKILL.md) — prioritize owned content + citation outreach for invisible topics.
- **Write the pages:** [content-brief](../content-brief/SKILL.md) — sales-depth pages for the topics you're losing.
- **Business outcome:** [conversion-tracking](../conversion-tracking/SKILL.md) — did visibility translate to leads.
