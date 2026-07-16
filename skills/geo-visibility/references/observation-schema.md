# GEO Visibility — Observation Schema

The input to `scripts/geo_visibility.py`. Assemble observations from all methods into one file, then score it.

```json
{
  "domain": "acme.com",
  "brand_terms": ["Acme", "AcmeSchedule"],
  "brand_domains": ["acme.com"],
  "competitors": ["Deputy", "When I Work", "Homebase"],
  "competitor_domains": {"Deputy": "deputy.com", "Homebase": "joinhomebase.com"},
  "observations": [
    {
      "topic": "best employee scheduling software for restaurants",
      "engine": "perplexity",
      "method": "api",
      "answer_text": "For restaurants, top picks are Deputy, Homebase, and AcmeSchedule ...",
      "cited_domains": ["deputy.com", "joinhomebase.com", "acme.com"],
      "brand_recommended": true
    },
    {
      "topic": "best employee scheduling software for restaurants",
      "engine": "web_proxy",
      "method": "web_proxy",
      "answer_text": "Deputy — best scheduling. Homebase free scheduling. When I Work shift planning.",
      "cited_domains": ["deputy.com", "joinhomebase.com", "wheniwork.com", "capterra.com"]
    }
  ]
}
```

## Fields

| Field | Required | Notes |
|---|---|---|
| `domain` | yes | The site being measured. |
| `brand_terms` | yes | Brand names as they appear in prose. Used for mention detection. |
| `brand_domains` | no | Defaults to `[domain]`. Used for citation detection. |
| `competitors` | yes | Competitor names (prose detection). |
| `competitor_domains` | no | Map of competitor → domain; improves citation detection and SOV. |
| `observations[].topic` | yes | The BOFU **topic** (rollup unit). Multiple observations can share a topic. |
| `observations[].engine` | yes | `perplexity` \| `chatgpt` \| `gemini` \| `ai_overviews` \| `web_proxy`. |
| `observations[].method` | yes | `paste` \| `api` \| `web_proxy` (fidelity label). |
| `observations[].answer_text` | yes | The answer prose (paste/api), or result titles+snippets (web_proxy). |
| `observations[].cited_domains` | no | Ordered sources (hosts or URLs). For `web_proxy`, the ranked result hosts. |
| `observations[].brand_recommended` | no | **Your** judgment from a real answer only. Omit for `web_proxy` and when unclear. |

## Scoring (how the engine reads this)

- **Mention** = a brand term appears in `answer_text`.
- **Citation** = a brand domain appears in `cited_domains`.
- **Rank** = competitors named before the brand in prose, +1 (falls back to cited position).
- **Per-observation score:** not present → 0; mentioned only → 50; cited → 75; cited + mentioned → 85; plus a small rank bonus (#1 +15, #2 +9, #3 +4) and +5 if `brand_recommended` is true.
- **Topic score** = average of its observations. **Share of voice** = brand hits ÷ (brand + competitor hits).
- **Program** = mean topic score, coverage %, cited %, avg SOV. Snapshot saved and diffed vs. the previous run.

Detection and scoring are deterministic; only `brand_recommended` is a human/agent judgment, and only from a real answer.
