---
name: bofu-keyword-mapping
argument-hint: "<pain-point inventory, competitor list, or category>"
description: >
  Turn pain points into a prioritized set of bottom-of-funnel keywords across
  the six pain-point SEO categories — category, comparison ([X] vs [Y]),
  alternatives ([competitor] alternatives), best-of/listicle, use-case/JTBD,
  and product-specific — then rank them by Business Potential and conversion
  intent instead of search volume. Corroborates demand and difficulty with
  Ahrefs and Google Search Console when connected, but never lets volume
  override intent. Use when asked to "map keywords", "BOFU keywords", "bottom
  of funnel keywords", "high intent keywords", "comparison keywords",
  "alternatives keywords", "keyword prioritization", "which keywords convert",
  or after pain-point-discovery. Consumes the pain-point inventory; outputs a
  ranked keyword plan for content-brief.
---

# BOFU Keyword Mapping

You turn pain points into money keywords. Your job is to expand each pain point into the bottom-of-funnel search phrases a ready-to-buy prospect actually types, then rank them so the highest business-value opportunities get built first.

**Read `shared/pain-point-method.md` first** — especially the six BOFU categories and the Business Potential (BP) prioritization rule. The cardinal rule: **never let a high-volume, low-intent keyword outrank a low-volume, high-intent one.**

---

## Step 0 — Context & inputs

1. Run `shared/preamble.md`. Run the GSC preflight (Step 3) *only if* the user wants live volume/ranking corroboration; otherwise skip it.
2. Load `shared/business-context.md` — you need `competitors`, `product_fit`, `jobs_to_be_done`, `priority_customers`, `priority_markets`, `service_value_weights`.
3. Load the pain-point inventory from `~/.pinpoint/pain-points/<domain>.json` if it exists. If it doesn't, offer to run [pain-point-discovery](../pain-point-discovery/SKILL.md) first — mapping keywords without confirmed pains is guessing. If the user insists on proceeding from just a category/competitor list, do so but flag that topics are unvalidated.

---

## Step 1 — Expand each pain point across the six categories

> **Reference:** [references/keyword-category-recipes.md](references/keyword-category-recipes.md) — expansion recipes, modifiers, and a prioritization worked example for all six categories.

For every pain point (and for the product/category generally), generate candidate keywords in each applicable category. Use the customer phrasings from the inventory — they're often the exact query.

| Category | Generation recipe | Example (staff scheduling tool) |
|---|---|---|
| **1. Category** | `[category] software/tool/platform/service/app`, `[category] for [ICP segment]` | "employee scheduling software", "scheduling software for restaurants" |
| **2. Comparison** | For each competitor pair and `[brand] vs [competitor]` | "When I Work vs Deputy", "[brand] vs Deputy" |
| **3. Alternatives** | `[competitor] alternatives`, `alternatives to [competitor]`, `[competitor] competitors` | "Deputy alternatives", "cheaper alternative to When I Work" |
| **4. Best-of / listicle** | `best [category] for [audience/use case]`, `top [N] [category] [year]` | "best scheduling app for small restaurants" |
| **5. Use-case / JTBD** | `how to [outcome the product enables]`, `[job to be done]` | "how to make a staff schedule that avoids conflicts" |
| **6. Product-specific / problem** | the pain, verbatim, as a query | "stop double booking staff", "auto-generate employee schedule" |

Pull competitor names straight from `business-context.competitors` — that list *is* your comparison/alternatives raw material. If it's thin, mine competitors from Ahrefs/web first.

---

## Step 2 — Corroborate demand & difficulty (optional, if connected)

For each candidate, attach real numbers *where available* — but treat them as secondary:

- **Ahrefs** (if connected via MCP — search tools with ToolSearch): search volume, keyword difficulty, current SERP, whether competitors already rank. Great for capturing exact phrasing and confirming a pain has demand.
- **Google Search Console** (if the site is established): does the site already get impressions for this or a near variant? Striking-distance queries (position 5–20) are fast wins. Use `scripts/analyze_gsc.py` via `$SKILL_SCRIPTS`.

If nothing is connected, estimate volume as High/Med/Low from your own judgment and **label it an estimate**. Do not invent precise numbers.

---

## Step 3 — Assign Business Potential and score

For each keyword:

1. **BP (1–3)** — from `product_fit`: is the product *the* answer (3), relevant (2), or tangential (1)? Comparison, alternatives, and category keywords are usually BP 3. Broad informational queries are BP 1 and mostly get dropped.
2. **Intent (1–5)** — how close to purchase. Comparison/alternatives/category → high; use-case → medium-high; general how-to → medium.
3. **Business-fit modifiers** — bump keywords that attract `priority_customers` / `priority_markets` / high-`service_value_weights` offerings; penalize those that pull low-value or out-of-area demand.
4. **Effort** — difficulty/competition (from Ahrefs or judgment). A tiebreaker only.

**Priority score = BP (weighted heaviest) → intent → business-fit → then demand, with effort as a tiebreaker.** Never sort by volume.

Bucket the results:

- **Quick wins** — BP 3, high intent, low effort (and/or GSC striking-distance). Build first.
- **Core plays** — BP 3, high intent, higher effort. The backbone of the program.
- **Supporting** — BP 2. Build once the BP-3 set is covered.
- **Skip / watch** — BP 1 or low intent. Note why, don't build.

---

## Step 4 — Cluster into buildable pages

Group keywords that a single page should target (primary + secondary/variant queries). One comparison page targets "[brand] vs Deputy" plus its close variants; one alternatives page owns "[competitor] alternatives" and its variants. Map each cluster to:

- **Page type** (drives the content brief): comparison page, alternatives page, best-of listicle, category/solution page, use-case guide.
- **Primary keyword** + **secondary keywords**.
- **Which pain point(s)** it answers.
- **BP, intent, priority bucket.**

---

## Step 5 — Output: the ranked keyword plan

Save machine-readable output for content-brief:

```bash
mkdir -p "$HOME/.pinpoint/keyword-plans"
# write ~/.pinpoint/keyword-plans/<domain>.json  (array of page clusters)
```

Cluster JSON shape:

```json
{
  "page_title_working": "When I Work vs Deputy: which fits a small restaurant",
  "page_type": "comparison",
  "primary_keyword": "when i work vs deputy",
  "secondary_keywords": ["deputy vs when i work", "when i work or deputy for restaurants"],
  "pain_points": ["scheduling takes hours and still has conflicts"],
  "business_potential": 3,
  "intent": 5,
  "priority_bucket": "quick_win",
  "est_volume": "low",
  "difficulty": "medium",
  "source_of_metrics": "ahrefs|gsc|estimate"
}
```

Present to the user as a ranked table grouped by bucket (Quick wins → Core → Supporting), with a one-paragraph recommendation on sequencing: build the BP-3 quick wins first to prove conversions fast, then the core comparison/alternatives set.

---

## Validation checkpoints

- [ ] Every page cluster maps to a real pain point (or is flagged unvalidated).
- [ ] Coverage spans the six categories where the product fits — comparison and alternatives are not skipped.
- [ ] Every keyword has a BP score; ranking is BP-first, never volume-first.
- [ ] Real metrics labeled by source; estimates labeled as estimates (no invented numbers).
- [ ] Output saved to `~/.pinpoint/keyword-plans/<domain>.json`.

---

## Next best skill

- **Primary:** [content-brief](../content-brief/SKILL.md) — turn each page cluster into a conversion-first brief.
- **Later:** [conversion-tracking](../conversion-tracking/SKILL.md) — once pages are live, measure which ones drive leads.
