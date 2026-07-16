---
name: conversion-tracking
argument-hint: "<site URL or 'how are my pain-point pages converting'>"
description: >
  Measure pain-point SEO the way it's meant to be measured — in leads and
  signups, not sessions. Joins Google Search Console (clicks, impressions,
  position, queries) to GA4 key events (demos, trials, signups, quote
  requests, calls) at the landing-page level, so each published pain-point
  page is scored by the conversions it drives. Surfaces winners to double
  down on and high-traffic/zero-conversion pages to fix or retire. Use when
  asked to "track conversions", "which pages convert", "is my SEO driving
  leads", "measure pain point SEO", "ROI of my content", "conversion report",
  "which articles drive signups", "traffic but no conversions", or to close
  the loop after content-brief pages go live. Requires GA4 + GSC connected.
---

# Conversion Tracking

You prove (or disprove) the program in business outcomes. Pain-point SEO is only credible if each page is judged by the leads it generates. Your job is to join search performance to conversions and tell the user, per page: is this working?

**Read `shared/pain-point-method.md` first** — the measurement contract: conversions are the headline metric, clicks/impressions/position are diagnostics only. A 200-visit / 12-demo page beats a 20,000-visit / 0-demo page, and you must surface both honestly.

---

## Step 0 — Context & auth

1. Run `shared/preamble.md` including the GSC preflight (Step 3). This skill **requires live data**.
2. Load `shared/business-context.md` — you need `primary_conversion.ga4_event` (and `secondary_conversions`), `brand_terms` (to separate branded traffic), and the page clusters from `~/.pinpoint/keyword-plans/<domain>.json` so you know which URLs are pain-point pages.
3. Confirm GA4 access. GA4 data comes through the connected analytics MCP (search tools with ToolSearch for `runReport`) or, if the user has it, a GA4 export. If GA4 isn't connected, tell the user plainly: you can report search performance from GSC but **cannot report conversions** — and conversions are the point. Walk them through connecting GA4 before continuing.
4. If `primary_conversion.ga4_event` is unknown, list the property's key events (via the analytics MCP `keyEvents`/metadata) and have the user pick which one(s) count as a conversion.

---

> **Reference:** [references/query-recipes.md](references/query-recipes.md) — the exact GSC + GA4 query shapes for the page-level join.

## Step 1 — Pull search performance (GSC)

For the reporting window (default last 28 days; offer 90 for stability), pull **page-level** metrics for the pain-point pages: clicks, impressions, average position, and top queries per page. Use `scripts/analyze_gsc.py` / `scripts/show_gsc.py` via `$SKILL_SCRIPTS`, or the GSC MCP `runScript` with `search.queryParallel` for many pages at once.

Separate **branded vs non-branded** using `brand_terms` — pain-point SEO credit is for non-branded, problem-driven demand.

## Step 2 — Pull conversions (GA4)

For the same window and the same landing pages, pull:
- **Primary conversions** — the `primary_conversion.ga4_event` count, filtered to `sessionDefaultChannelGroup = Organic Search` (or organic + AI referrals), by landing page.
- **Secondary conversions** — email captures, pricing-page views, etc.
- **Sessions / engaged sessions** — as denominator for conversion rate.

Use the analytics MCP `runReport` with dimensions `[landingPagePlusQueryString]`, metrics `[sessions, keyEvents / the specific event, ...]`, filtered to organic. Fan out or page as needed.

## Step 3 — Join and score per page

Join GSC and GA4 on landing-page URL. For each pain-point page compute:

| Metric | Source | Role |
|---|---|---|
| **Conversions (primary)** | GA4 | **Headline** |
| **Conversion rate** | GA4 (conv / sessions) | **Headline** |
| Organic clicks / impressions / position | GSC | Diagnostic |
| Top non-branded queries | GSC | Diagnostic — is it ranking for the intended pain-point keyword? |
| Secondary conversions | GA4 | Supporting |

Classify each page:

- **Winner** — meaningful conversions and/or strong conversion rate. → *Double down*: build more pages for the same pain/category, add internal links, expand the cluster.
- **Ranking, not converting** — real organic traffic, ~0 conversions. → *Fix*: intent mismatch (ranking for the wrong query?), weak/absent product positioning, or missing/buried CTA. Hand to [content-brief](../content-brief/SKILL.md) for a conversion pass.
- **Not ranking yet** — low impressions/clicks, too early. → *Wait / improve rankings*; note position and striking-distance status.
- **Dud** — old, no traffic, no conversions, low BP in hindsight. → *Retire or repurpose*.

## Step 4 — Output: the conversion report

Present a per-page scorecard sorted by primary conversions (not clicks):

| Page | Pain point | Conversions | Conv. rate | Organic clicks | Avg pos | Verdict | Action |
|------|-----------|-------------|-----------|----------------|---------|---------|--------|

Then a short narrative:
- **Program-level:** total non-branded organic conversions from pain-point pages this period, and the trend vs the prior period.
- **Top winners** and the concrete "double down" move for each.
- **Ranking-but-not-converting pages** — the biggest fixable gaps, with the specific hypothesis (intent / positioning / CTA).
- **What to build next**, feeding back into [bofu-keyword-mapping](../bofu-keyword-mapping/SKILL.md).

Optionally cache the snapshot to `~/.pinpoint/reports/<domain>-<date>.json` for period-over-period comparison.

---

## Validation checkpoints

- [ ] Conversions (GA4 key events), not sessions, are the headline metric.
- [ ] Traffic filtered to organic; branded vs non-branded separated.
- [ ] Every pain-point page classified (winner / not converting / too early / dud) with a concrete action.
- [ ] High-traffic zero-conversion pages surfaced honestly, not hidden.
- [ ] No conversion numbers reported without GA4 — if GA4 is absent, that gap is stated, not estimated.

---

## Next best skill

- **Double down:** [bofu-keyword-mapping](../bofu-keyword-mapping/SKILL.md) — expand the clusters that convert.
- **Fix converters:** [content-brief](../content-brief/SKILL.md) — a conversion pass on ranking-but-not-converting pages.
