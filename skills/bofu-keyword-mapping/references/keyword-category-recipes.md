# BOFU Keyword Category Recipes

Expansion recipes for turning pain points into bottom-of-funnel keywords across the six categories. Feed each recipe the pain point's customer phrasings, your `competitors`, your `icp`/segments, and your `jobs_to_be_done`. Every keyword still gets a Business Potential score (see the SKILL) — these recipes generate candidates; ranking is BP-first, never volume-first.

Running example: a staff-scheduling SaaS. Category = "employee scheduling software". Competitors = Deputy, When I Work, Homebase. ICP segments = restaurants, retail, healthcare.

---

## 1. Category

`[category] software | tool | app | platform | system`
`[category] for [ICP segment]`
`[category] for [company size / role]`

> employee scheduling software · scheduling software for restaurants · staff scheduling app for small business

BP usually 3. High intent — the searcher wants a *type* of solution.

## 2. Comparison

`[competitor A] vs [competitor B]`
`[your brand] vs [competitor]`
`[competitor] vs [competitor] for [segment]`

> When I Work vs Deputy · Deputy vs Homebase · [brand] vs When I Work for restaurants

BP 3, highest intent — the searcher is choosing between named options, one often you. Generate every relevant pair, not just pairs involving you (you can rank for competitor-vs-competitor and insert yourself as the third option).

## 3. Alternatives

`[competitor] alternatives`
`alternatives to [competitor]`
`[competitor] competitors`
`cheaper | free | better alternative to [competitor]`
`[competitor] alternative for [segment]`

> Deputy alternatives · alternatives to When I Work · cheaper alternative to Homebase

BP 3 — the searcher is unhappy with or priced out of a known tool. Mine competitor 1–3★ reviews for the *reason* they're leaving; lead the page with that switching pain.

## 4. Best-of / listicle

`best [category] for [segment | use case]`
`top [N] [category] [year]`
`best [category] for [company size]`
`best free [category]`

> best scheduling app for restaurants · top 7 employee scheduling tools · best free staff scheduling software

BP 2–3. Segment-qualified demand — the searcher wants a vetted shortlist for *their* situation.

## 5. Use-case / JTBD

`how to [outcome the product enables]`
`[job to be done]`
`how to [outcome] without [pain]`
`[task] for [segment]`

> how to make a staff schedule that avoids conflicts · how to schedule employees across multiple locations · automate shift scheduling

BP 2–3. The searcher describes the job; the product is the fast way to do it. Teach the method genuinely, then show the product doing it.

## 6. Product-specific / problem

The pain, verbatim, as a query (straight from the pain-point phrasings):

> stop double booking staff · auto-generate employee schedule · see labor cost while scheduling

BP 3, often low volume, very high fit. The purest pain point — usually discovered from VoC, not keyword tools.

---

## Modifiers to layer onto any category

- Segment: `for restaurants`, `for retail`, `for healthcare`, `for small business`, `for enterprise`
- Geography (if local): `in [city]`, `near me`
- Price posture: `free`, `cheap`, `affordable`, `pricing`
- Qualifier: `for [role]`, `for [team size]`, `[year]`

---

## Clustering into buildable pages

Group a primary keyword with its close variants into one page (one comparison page owns "[brand] vs Deputy" + variants). Map each cluster to a **page type** (comparison / alternatives / best-of / category / use-case), its **pain point(s)**, and **BP + intent + priority bucket**. Save clusters to `~/.pinpoint/keyword-plans/<domain>.json`.

## Prioritization worked example

| Keyword | Category | Est. vol | BP | Intent | Bucket |
|---|---|---|----|--------|--------|
| stop double booking staff | product-specific | Low | 3 | 5 | **Quick win** |
| Deputy alternatives | alternatives | Med | 3 | 5 | **Quick win** |
| When I Work vs Deputy | comparison | Med | 3 | 5 | Core |
| best scheduling app for restaurants | best-of | Med | 3 | 4 | Core |
| how to schedule across locations | use-case | Low | 2 | 4 | Supporting |
| what is employee scheduling | informational | High | 1 | 1 | **Skip** |

Note the inversion the method demands: the high-volume "what is employee scheduling" (BP 1) is **skipped**, while the low-volume "stop double booking staff" (BP 3) is a **quick win**. Volume never overrides BP.
