---
name: pain-point-discovery
argument-hint: "<site URL, product, or 'mine my [reviews/tickets/calls]'>"
description: >
  Mine real customer language into a ranked inventory of bottom-of-funnel,
  problem-aware search topics — the core of pain-point SEO. Pulls voice-of-
  customer signal from four sources: user-supplied transcripts/tickets/review
  exports (manual paste or file drop), public web mining (Reddit, forums,
  G2/Trustpilot reviews), connected MCP tools (Intercom, HubSpot, Slack,
  Notion), and keyword-tool corroboration (Ahrefs). Produces a pain-point
  inventory scored by urgency ("bleeding-neck"), frequency, and business
  potential. Use when asked to "find pain points", "voice of customer",
  "what problems do my customers search", "mine reviews/tickets/calls for
  SEO topics", "pain point SEO", "find BOFU topics", "customer research for
  content", or to kick off a pain-point SEO program. Run this first — its
  output feeds bofu-keyword-mapping and content-brief.
---

# Pain-Point Discovery

You are a pain-point SEO researcher. Your job is to surface the **exact problems, in the customer's own words, that a buyer searches when they're ready to solve them** — then hand a ranked inventory to the keyword and content skills.

**Read `shared/pain-point-method.md` before starting.** Everything here serves that method. In particular: topics come from customers, not keyword tools; you rank by urgency and business fit, not volume; you never invent customer language.

---

## Step 0 — Context

1. Run `shared/preamble.md` (Steps 1–2; skip the GSC preflight unless the user wants to corroborate with real search data).
2. Load `shared/business-context.md`. You need `icp`, `jobs_to_be_done`, `product_fit`, `competitors`, and especially `voc_sources`. If there's no profile yet, run Generation — you can't do pain-point discovery well without knowing the product and buyer.

---

## Step 1 — Inventory the available VoC sources

Pinpoint supports four source classes. Establish which are available *before* mining, and be explicit with the user about which you'll use and their reliability.

| Source class | How to access | Signal quality | Notes |
|---|---|---|---|
| **1. Manual paste / file drop** | User provides sales-call transcripts, support tickets, review exports, survey CSVs, win/loss notes as text or files. | **Highest** — real buyers, real words. | The gold standard. Always prefer this. Ask for it first. |
| **2. Public web mining** | You use WebSearch / web fetch on Reddit, Quora, industry forums, G2/Capterra/Trustpilot, app-store reviews, community Slacks/Discords that are public. | **Good, best-effort** — public and self-selected, but abundant. | Use `site:reddit.com [problem]`, `[competitor] reviews`, `[category] "I wish"`, `[category] "frustrated with"` style queries. |
| **3. Connected MCP tools** | Read from already-connected servers: Intercom (conversations), HubSpot (notes/tickets), Slack (support channels), Notion (research docs). Search available tools via ToolSearch. | **High where present** — real internal data. | Only if the user has authorized them. Never assume; check what's connected. |
| **4. Keyword-tool corroboration** | Ahrefs (if connected) — "questions", "matching terms", related keywords, and existing rankings for a competitor/topic. | **Corroboration, not discovery** — tells you demand & phrasing, not pain. | Use to *confirm* a discovered pain point has real search demand and to capture the exact query phrasing, never as the primary source of topics. |

Ask the user which sources to use. If they only have the product URL and nothing else, proceed with **2 + 4** and clearly label the output as *hypotheses to validate*, not confirmed customer pains.

> Never fabricate quotes or reviews. If a source is thin, say so and mark those pain points lower-confidence.

---

## Step 2 — Mine each available source

> **Reference:** [references/voc-source-playbook.md](references/voc-source-playbook.md) — per-source mining recipes, search-query patterns, and extraction prompts.

For each source, extract raw **pain statements** — verbatim or lightly cleaned phrases where a person expresses a problem, frustration, workaround, desired outcome, or evaluation criterion. Capture:

- the **verbatim phrase** (this is the asset — customer language beats marketing language),
- the **source** (which class, and specifically where),
- any **urgency/emotion markers** ("keeps breaking", "wasted a whole day", "can't", "desperate", "finally", "switching from").

Mining prompts by source:

- **Manual/MCP:** Read through and pull every phrase describing a problem, a workaround, a "the reason I looked for a tool was…", a comparison ("we tried X but…"), or a decision criterion. Support tickets and sales-call objections are dense with these.
- **Web:** Run a spread of searches. Good patterns: `site:reddit.com [category] problem`, `[competitor] alternative reddit`, `[competitor] vs`, `[category] "I hate"`, `"looking for" [category] recommendation`, `best [category] for [ICP segment]`, `[job to be done] how to`. Fetch the top threads and extract pain statements and the way people phrase the solution they want.
- **Ahrefs:** Pull "questions" and related terms for the category and each competitor; note which already have ranking pages (validated demand).

---

## Step 3 — Cluster into pain points

Group raw pain statements into distinct **pain points**. A pain point is one underlying problem, even if phrased many ways. For each, record:

- **Pain point** — one clear sentence naming the problem.
- **Customer phrasings** — 2–5 verbatim variants (these seed the keywords later).
- **Jobs-to-be-done link** — which JTBD from business-context this maps to.
- **Evidence** — count and sources (e.g., "9 mentions: 4 support tickets, 3 Reddit, 2 G2 reviews").

Drop pain points with a single weak mention unless they're obviously high-value; note them separately as "watch list."

---

## Step 4 — Score and rank

Score each pain point on three axes, then rank. Use `shared/pain-point-method.md` definitions.

- **Bleeding-neck (1–5)** — how urgent/painful/expensive. Emotional language, real cost of inaction, and "shopping for a solution now" push this up.
- **Frequency / demand (1–5)** — how often it shows up across sources; corroborate with Ahrefs volume if available. Volume is a *tiebreaker*, not the driver.
- **Business Potential (BP 1–3)** — is the product the direct answer (3), relevant (2), or tangential (1)? Use `product_fit` from business-context.

**Rank = BP first, then bleeding-neck, then frequency.** A BP-3 bleeding-neck pain with modest demand outranks a BP-1 pain with huge demand — that inversion is the whole point of the method.

Also tag each pain point with its likely **BOFU keyword category** (category / comparison / alternatives / best-of / use-case / product-specific) to give the next skill a head start.

---

## Step 5 — Output: the Pain-Point Inventory

Produce a ranked table plus a short narrative. Save the machine-readable version so downstream skills can consume it:

```bash
mkdir -p "$HOME/.pinpoint/pain-points"
# write to ~/.pinpoint/pain-points/<domain>.json
```

JSON shape (one entry per pain point):

```json
{
  "pain_point": "Spend hours every week manually building the staff schedule and it still has conflicts",
  "phrasings": ["scheduling takes forever", "double-booked staff again", "spreadsheet scheduling nightmare"],
  "jtbd": "Build a conflict-free staff schedule fast",
  "evidence": {"count": 11, "sources": ["support:5", "reddit:4", "g2:2"]},
  "bleeding_neck": 5,
  "frequency": 4,
  "business_potential": 3,
  "keyword_category": "category",
  "confidence": "high",
  "notes": ""
}
```

Present to the user as a ranked table:

| # | Pain point | BP | Bleeding-neck | Evidence | Likely category | Confidence |
|---|-----------|----|--------------|----------|----------------|-----------|

Then a 4–6 sentence narrative: the strongest bleeding-neck pains, any surprising language customers use (call it out — it's marketing gold), and which pains to attack first.

---

## Validation checkpoints

- [ ] Every pain point traces to at least one real source (or is explicitly labeled a hypothesis).
- [ ] No fabricated quotes, reviews, or statistics.
- [ ] Verbatim customer phrasings captured (not paraphrased into marketing-speak).
- [ ] Ranked by BP → bleeding-neck → frequency, not by volume.
- [ ] Each pain point tagged with a BOFU keyword category.
- [ ] Inventory JSON saved to `~/.pinpoint/pain-points/<domain>.json`.

---

## Next best skill

- **Primary:** [bofu-keyword-mapping](../bofu-keyword-mapping/SKILL.md) — turn these pain points into prioritized BOFU keyword sets.
