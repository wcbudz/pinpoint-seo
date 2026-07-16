---
name: content-brief
argument-hint: "<page cluster, keyword, or 'brief for [competitor] alternatives'>"
description: >
  Generate a conversion-first content brief (or full draft) for a pain-point
  page, following the page archetypes that convert in pain-point SEO —
  comparison ([X] vs [Y]), alternatives ([competitor] alternatives),
  best-of/listicle, category/solution, and use-case/JTBD pages. Unlike
  traditional SEO briefs, these position the product honestly inside the
  content and are built to convert, not just rank — and are dual-purpose for
  GEO (structured to be cited by ChatGPT, Perplexity, Google AI Overviews).
  Use when asked to "write a content brief", "brief for [topic]", "outline a
  comparison page", "alternatives page", "best-of post", "how should I
  structure this page to convert", "content brief for a BOFU keyword", or
  after bofu-keyword-mapping. Consumes a keyword-plan cluster; outputs a brief
  ready for a writer or for direct drafting.
---

# Content Brief

You write conversion-first briefs for pain-point pages. The reader arrives problem-aware and evaluating solutions, so the page must *help them decide* and make it obvious your product is a legitimate answer — without lying, hiding limitations, or burying the value.

**Read `shared/pain-point-method.md` first.** Two non-negotiables: the product goes *in* the content (this is not traditional keep-the-product-out SEO), and you never fabricate stats, quotes, or citations — for ranking or for GEO.

---

## Step 0 — Context & inputs

1. Run `shared/preamble.md` (Steps 1–2; GSC preflight only if the user wants live SERP/striking-distance context).
2. Load `shared/business-context.md` — `product_summary`, `icp`, `jobs_to_be_done`, `competitors`, `product_fit`, `primary_conversion`, and any `local_proof_points`/differentiators.
3. Load the target page cluster from `~/.pinpoint/keyword-plans/<domain>.json` (or take a keyword/topic directly from the user). You need: page type, primary + secondary keywords, the pain point(s) it answers, and BP.

If BP is 1, push back: a page where the product is only tangential rarely converts and dilutes the program. Recommend a BP-2/3 topic instead.

---

## Step 1 — Choose the archetype

The page type from the cluster maps to a proven structure. Use the matching template in `references/page-archetypes.md`.

| Page type | When | Conversion mechanic |
|---|---|---|
| **Comparison** (`X vs Y`) | Buyer deciding between named tools | Honest side-by-side; win the criteria that matter to your ICP; clear "choose X if… / choose Y if…" verdict |
| **Alternatives** (`[competitor] alternatives`) | Buyer leaving/priced out of a known tool | List real alternatives *including yourself*; lead with the switching pain you solve |
| **Best-of / listicle** (`best [category] for [segment]`) | Buyer wants a vetted shortlist for their situation | Genuine, criteria-based list; place yourself honestly where you fit the segment best |
| **Category / solution** (`[category] software`) | Buyer wants a type of solution | Explain the category, the buying criteria, then your product as a strong fit |
| **Use-case / JTBD** (`how to [outcome]`) | Buyer wants to accomplish the job | Teach the method genuinely; show the product as the fastest way to do it |

---

## Step 2 — Build the brief

Produce a brief a writer (human or AI) can execute without guessing. Include:

**1. Targeting & intent**
- Primary keyword, secondary keywords, the pain point(s) answered, BP and intent.
- Search intent in one sentence: what the reader wants to walk away knowing/deciding.

**2. Angle & positioning**
- The single most important thing this page must convince the reader of.
- Where and how the product appears (honest role — BP 3 "the answer" vs BP 2 "one strong option").
- The differentiators/proof points to use (from business-context; real only).

**3. Outline (H1 → H2/H3)**
- Full heading structure following the archetype template.
- For comparison/alternatives/best-of: the exact **evaluation criteria** to compare on (choose criteria where the ICP's pain is felt and where you're honestly strong).
- Where a comparison **table** goes (AI engines and skimmers both need it).
- Where the **verdict / recommendation** goes — early *and* reinforced at the end.

**4. Conversion elements**
- Primary CTA tied to `primary_conversion` (demo/trial/quote) and where it appears (not only at the bottom).
- Secondary CTA / lead capture.
- Objection handling: the top 2–3 objections this buyer has, addressed in-page.

**5. Evidence to gather (real only)**
- What claims need a source, and where to find them (product docs, real reviews, first-party data). Mark anything that must be verified before publishing. **Never invent numbers or quotes.**

**6. GEO structuring (dual-purpose)**
- Lead each major section with a **self-contained, extractable answer sentence** (the direct answer to the query), then support it — so AI engines can quote it.
- Use a comparison table with explicit criteria; state "best for X" verdicts plainly.
- Cover pros *and* cons honestly — balanced content gets cited more.
- Add a short FAQ answering the adjacent questions AI engines synthesize (`[X] vs [Y]` pages should answer "which is cheaper", "which is better for [segment]", etc.).
- See `references/geo-checklist.md`.

**7. Meta**
- Working title (CTR-oriented, includes primary keyword), meta description, suggested URL slug.
- Internal links: to/from related pain-point pages and the product/pricing page.

---

## Step 3 — Optional: draft it

If the user wants the full article, hand this brief to [content-writer](../content-writer/SKILL.md) — it writes to the Grow & Convert craft in `shared/writing-principles.md` (SERP-driven angle, pain-point lead, product woven as demonstration, the Detail Principle, Originality Nuggets, real CTA, on-page + meta, anti-Mirage, no fabrication). Don't duplicate that logic here; the brief is the input, `content-writer` is the drafter.

Save the brief (and any draft) under a repo-local `content/` folder or wherever the user's CMS workflow expects; do not write into `~/.pinpoint/` (that's for machine state, not deliverables).

---

## Validation checkpoints

- [ ] Brief maps to a BP-2/3 page (pushed back if BP 1).
- [ ] Product positioned honestly inside the content, not hidden.
- [ ] Comparison/alternatives/best-of pages use explicit, ICP-relevant criteria and a clear verdict.
- [ ] Conversion CTA tied to the real `primary_conversion`, placed more than once.
- [ ] GEO structuring applied (extractable answers, table, pros/cons, FAQ).
- [ ] No fabricated stats, quotes, or citations; unverified claims flagged `[VERIFY]`.

---

## Next best skill

- **Write it:** [content-writer](../content-writer/SKILL.md) — turn this brief into the full article.
- **After publishing:** [conversion-tracking](../conversion-tracking/SKILL.md) — measure whether the page actually drives leads, and iterate.
