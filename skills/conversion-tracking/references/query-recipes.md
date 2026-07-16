# Conversion Tracking — Query Recipes

The exact query shapes for joining Google Search Console (search performance) to GA4 (conversions) at the landing-page level. The headline metric is **conversions**, not sessions; GSC data is diagnostic.

Assumes `shared/preamble.md` has run (`$SKILL_SCRIPTS` set, GSC auth ready) and you have `primary_conversion.ga4_event` + `brand_terms` from business-context.

---

## 1. GSC — page-level performance

Via the bundled script (default last 28 days; offer 90 for stability):

```bash
python3 "$SKILL_SCRIPTS/analyze_gsc.py" --url "https://example.com" --days 28
python3 "$SKILL_SCRIPTS/show_gsc.py"     # quick summary view
```

Or, if the GSC MCP is connected, fan out with `search.queryParallel` — per pain-point page, pull clicks/impressions/position and top queries:

```js
// GSC MCP runScript — page-level, last 28 days
search.query({
  startDate: "<28d ago>", endDate: "<today>",
  dimensions: ["page", "query"],
  dimensionFilterGroups: [{ filters: [
    { dimension: "page", operator: "equals", expression: "https://example.com/deputy-alternatives" }
  ]}],
  rowLimit: 25
})
```

**Branded vs non-branded:** split queries using `brand_terms`. Pain-point SEO credit is for *non-branded*, problem-driven demand — filter branded queries out of the headline, report them separately.

**Striking distance:** flag queries at average position 5–20 — the fast wins to push.

---

## 2. GA4 — conversions by landing page (organic only)

Via the connected analytics MCP (`runReport`). Filter to organic and group by landing page:

```js
analytics.runReport({
  dateRanges: [{ startDate: "<28d ago>", endDate: "<today>" }],
  dimensions: [{ name: "landingPagePlusQueryString" }, { name: "sessionDefaultChannelGroup" }],
  metrics: [{ name: "sessions" }, { name: "keyEvents" }],   // or the specific event
  dimensionFilter: { filter: {
    fieldName: "sessionDefaultChannelGroup",
    stringFilter: { value: "Organic Search" }               // add "Referral" for AI referrers if desired
  }}
})
```

For a specific conversion event, filter `eventName` to `primary_conversion.ga4_event` and use the `eventCount`/`keyEvents` metric. Pull `secondary_conversions` (email captures, pricing views) in the same pass.

**AI referrals (optional):** to attribute AI-driven demand, also pull sessions where the referrer host is `chatgpt.com`, `perplexity.ai`, etc. (a floor — it undercounts; see `shared/geo-method.md` on holistic attribution).

---

## 3. Join and classify

Join GSC and GA4 on the landing-page URL. Per pain-point page compute:

| Metric | Source | Role |
|---|---|---|
| Primary conversions | GA4 | **Headline** |
| Conversion rate (conv ÷ sessions) | GA4 | **Headline** |
| Organic clicks / impressions / avg position | GSC | Diagnostic |
| Top non-branded queries | GSC | Diagnostic (ranking for the intended pain keyword?) |
| Secondary conversions | GA4 | Supporting |

Classify each page: **Winner** (convert → double down) · **Ranking, not converting** (traffic, ~0 conv → fix intent/positioning/CTA via `content-writer`) · **Not ranking yet** (too early) · **Dud** (retire/repurpose).

Sort the report by **primary conversions**, never by clicks. Optionally snapshot to `~/.pinpoint/reports/<domain>-<date>.json` for period-over-period comparison.
