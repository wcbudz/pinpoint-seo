#!/usr/bin/env python3
"""
geo_perplexity.py — best-effort real answer-engine reads via the Perplexity API.

Perplexity's Sonar models answer with live web grounding and return the sources
they cite — the closest thing to "what an AI answer engine said" that Pinpoint
can obtain programmatically. This script runs one or more BOFU prompts and emits
observations in the exact shape geo_visibility.py expects.

This is OPTIONAL. It requires the user's own PERPLEXITY_API_KEY (read from env or
~/.pinpoint/.env). Without a key it exits cleanly with code 2 so the calling
skill falls back to the web-search grounding proxy and paste-in methods. It never
fabricates an answer — no key means no output, not a guessed result.

Usage:
  python3 geo_perplexity.py --prompts prompts.txt --out observations.json
  python3 geo_perplexity.py --prompt "best X for Y" --prompt "X alternatives"
  # prompts.txt: one BOFU prompt per line (blank lines / # comments ignored)

Emits (to --out or stdout):
  {"observations": [ {topic, engine:"perplexity", method:"api", answer_text,
                      cited_domains:[...]}, ... ]}
Merge these into your geo_visibility.py input's "observations" list.
"""

import argparse
import json
import os
import sys
from urllib.parse import urlparse

API_URL = "https://api.perplexity.ai/chat/completions"
DEFAULT_MODEL = "sonar"


def load_api_key():
    key = os.environ.get("PERPLEXITY_API_KEY")
    if key:
        return key.strip()
    for env_file in [".env", ".env.local", os.path.expanduser("~/.pinpoint/.env")]:
        try:
            with open(env_file) as fh:
                for line in fh:
                    line = line.strip()
                    if line.startswith("PERPLEXITY_API_KEY="):
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
        except FileNotFoundError:
            continue
    return None


def hosts_from_citations(payload):
    """Pull cited hostnames from a Perplexity response, defensively.

    Perplexity has returned citations in a couple of shapes across versions:
    a top-level `citations` list of URL strings, and/or `search_results` with
    `url` fields. Parse whichever is present, in cited order, de-duplicated.
    """
    urls = []
    if isinstance(payload.get("citations"), list):
        urls.extend([c for c in payload["citations"] if isinstance(c, str)])
    if isinstance(payload.get("search_results"), list):
        urls.extend([r.get("url") for r in payload["search_results"] if isinstance(r, dict) and r.get("url")])
    hosts, seen = [], set()
    for u in urls:
        try:
            h = urlparse(u).netloc.lower()
        except Exception:
            continue
        if h.startswith("www."):
            h = h[4:]
        if h and h not in seen:
            seen.add(h)
            hosts.append(h)
    return hosts


def query(prompt, api_key, model):
    """Call Perplexity. Uses stdlib urllib so there are no dependencies."""
    import urllib.request

    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        API_URL, data=body, method="POST",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = json.load(resp)
    content = ""
    try:
        content = payload["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        content = ""
    return {
        "topic": prompt,
        "engine": "perplexity",
        "method": "api",
        "answer_text": content,
        "cited_domains": hosts_from_citations(payload),
    }


def main():
    ap = argparse.ArgumentParser(description="Query Perplexity Sonar for GEO visibility observations.")
    ap.add_argument("--prompt", action="append", default=[], help="A BOFU prompt (repeatable).")
    ap.add_argument("--prompts", help="File with one prompt per line.")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"Perplexity model (default: {DEFAULT_MODEL}).")
    ap.add_argument("--out", help="Write observations JSON here (default: stdout).")
    args = ap.parse_args()

    prompts = list(args.prompt)
    if args.prompts:
        with open(args.prompts) as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#"):
                    prompts.append(line)
    if not prompts:
        sys.exit("ERROR: provide --prompt and/or --prompts.")

    api_key = load_api_key()
    if not api_key:
        print("Perplexity API key not found (PERPLEXITY_API_KEY in env or ~/.pinpoint/.env).\n"
              "Skipping the Perplexity method — use the web-search grounding proxy or paste-in instead.",
              file=sys.stderr)
        sys.exit(2)

    observations, errors = [], []
    for p in prompts:
        try:
            observations.append(query(p, api_key, args.model))
        except Exception as e:  # network/API/parse — report, don't fabricate
            errors.append({"prompt": p, "error": str(e)})
            print(f"WARN: Perplexity query failed for '{p}': {e}", file=sys.stderr)

    result = {"observations": observations}
    if errors:
        result["errors"] = errors
    text = json.dumps(result, indent=2)
    if args.out:
        open(args.out, "w").write(text)
        print(f"Wrote {len(observations)} observation(s) to {args.out}"
              + (f" ({len(errors)} failed)" if errors else ""), file=sys.stderr)
    else:
        print(text)


if __name__ == "__main__":
    main()
