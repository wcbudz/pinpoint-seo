# Pinpoint Business Context

Business context captures the stable facts a pain-point SEO program needs but shouldn't re-ask every run: who the buyer is, what the product actually does, who the named competitors are (the raw material for comparison/alternatives keywords), what a conversion is, and which voice-of-customer sources exist. Caching these makes every skill's output specific instead of generic.

This is shared logic. Any Pinpoint skill can reference it. The invoking skill controls when it runs. Assumes `preamble.md` has run. Requires `$TARGET_URL` (the site) from the invoking skill.

---

## Cache location

```bash
DOMAIN=$(python3 -c "import sys; from urllib.parse import urlparse; print(urlparse(sys.argv[1]).netloc.lstrip('www.'))" "$TARGET_URL")
BC_FILE="$HOME/.pinpoint/business-context/$DOMAIN.json"
mkdir -p "$HOME/.pinpoint/business-context"
```

---

## Loading

```bash
if [ -f "$BC_FILE" ]; then
  AGE_DAYS=$(python3 -c "
import json,sys
from datetime import datetime,timezone
d=json.load(open(sys.argv[1]))
g=datetime.fromisoformat(d.get('generated_at','1970-01-01T00:00:00+00:00'))
print((datetime.now(timezone.utc)-g.astimezone(timezone.utc)).days)
" "$BC_FILE")
  cat "$BC_FILE"
  [ "$AGE_DAYS" -lt 90 ] && echo "CACHE_STATUS=fresh_loaded" || echo "CACHE_STATUS=stale"
else
  echo "CACHE_STATUS=not_found"
fi
```

- **`fresh_loaded`** — use it; tell the user "Using cached profile for **$DOMAIN** (saved $AGE_DAYS days ago) — say *'refresh business context'* to update." Skip the questions below.
- **`stale`** — load as pre-fill and confirm/correct rather than re-asking from scratch.
- **`not_found`** — run Generation.

---

## Generation

Infer as much as possible before asking. From the homepage, GSC (if connected), and any VoC the user has already shared, pre-fill everything you can. Then ask only what's missing, as one compact checklist. Partial answers beat none.

> I'm building a pain-point profile for **$DOMAIN** so every recommendation is specific to your business and buyer. Answer what you can — I'll infer the rest:
>
> 1. **What the product does & who it's for** — one or two sentences (this becomes your ICP).
> 2. **Primary conversion** — what counts as a win? (demo, trial signup, quote request, call, purchase, qualified lead) and the GA4 event name if you know it.
> 3. **Named competitors** — 3–8 tools/brands buyers compare you to. *(These become your comparison & alternatives keywords — important.)*
> 4. **Jobs-to-be-done** — the top 3–5 outcomes customers hire you to achieve, in their words.
> 5. **Where the product fits honestly** — for which searches is your product genuinely *the* answer (BP 3) vs. merely relevant (BP 2)?
> 6. **Voice-of-customer sources you have** — sales-call notes/transcripts, support tickets, reviews (G2/Trustpilot/app stores), community threads (Reddit/forums/Slack/Discord), survey responses, win/loss notes. List what exists and where.
> 7. **Priority customers & markets** — highest-value segments, geographies, margins; anything to deprioritize.

Wait for the user's response before continuing.

### Save

Normalize and write to cache:

```python
import json, os
from datetime import datetime, timezone

domain     = "$DOMAIN"
target_url = "$TARGET_URL"

data = {
    "domain": domain,
    "target_url": target_url,
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "product_summary": "<what it does, 1-2 sentences>",
    "icp": "<who it's for — role, company type, situation>",
    "primary_conversion": {"type": "<demo|trial|quote|call|purchase|lead>", "ga4_event": "<event name or null>"},
    "secondary_conversions": ["<email capture>", "<pricing view>"],
    "competitors": ["<brand1>", "<brand2>"],        # raw material for comparison/alternatives keywords
    "jobs_to_be_done": ["<jtbd1>", "<jtbd2>"],
    "product_fit": {                                 # governs BP scoring
        "direct_bp3": ["<searches where product IS the answer>"],
        "relevant_bp2": ["<searches where product helps>"]
    },
    "voc_sources": [                                 # inventory, not the data itself
        {"type": "sales_calls|support|reviews|community|survey|win_loss", "location": "<file path / URL / tool>", "notes": ""}
    ],
    "priority_customers": {"primary": ["<high-value segments>"], "deprioritized": ["<low-value segments>"]},
    "priority_markets": ["<geos>"],
    "service_value_weights": {"<offering>": "<relative margin/priority>"},
    "brand_terms": ["<brand name variants>"],
    "notes": "<note anything inferred rather than user-provided>"
}

bc = os.path.expanduser(f"~/.pinpoint/business-context/{domain}.json")
os.makedirs(os.path.dirname(bc), exist_ok=True)
json.dump(data, open(bc, "w"), indent=2)
print(f"Saved {bc}")
```

Confirm: "Pain-point profile saved for **$DOMAIN** — I'll use it automatically in all future Pinpoint work."

---

## How each field is used

| Field | Used by | For |
|-------|---------|-----|
| `icp` | all | keep topics and language matched to the real buyer |
| `primary_conversion` / `ga4_event` | conversion-tracking | join pages to real business outcomes |
| `competitors` | bofu-keyword-mapping | generate comparison (`X vs Y`) and alternatives (`X alternatives`) keywords |
| `jobs_to_be_done` | pain-point-discovery, content-brief | frame use-case / JTBD topics in customer language |
| `product_fit` | bofu-keyword-mapping | assign Business Potential (BP 3 vs BP 2 vs BP 1) |
| `voc_sources` | pain-point-discovery | know where to mine real pain-point language |
| `priority_customers` / `priority_markets` / `service_value_weights` | bofu-keyword-mapping | rank by business value, not just intent |
| `brand_terms` | conversion-tracking | separate branded from non-branded performance |

---

## Refreshing

If the user says "refresh business context" / "update my profile":

```bash
rm -f "$BC_FILE"
```

Then re-run Generation.
