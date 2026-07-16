---
name: content-writer
argument-hint: "<keyword, brief, or URL to write/improve>"
description: >
  Write or improve a full SEO article that ranks AND converts, following the
  Grow & Convert content-writing method. Starts from a bottom-of-funnel
  keyword/pain point, runs SERP analysis (the #1 step) to nail search intent,
  sets post type and a differentiating angle, then drafts original, non-
  beginner content — leading with the pain point, weaving the product in as
  demonstration, using the Detail Principle (concrete examples, data,
  screenshots) and Originality Nuggets, and closing with a real CTA. Finishes
  with on-page keyword coverage (no stuffing) and a click-pitch meta
  description. Never ships generic "Mirage Content" and never fabricates
  evidence. Use when asked to "write a blog post/article", "draft content",
  "write a comparison/alternatives/best-of page", "improve/rewrite this page",
  "make this page rank/convert", "SEO content writing", or "write content for
  [keyword]". Consumes a content-brief if one exists; runs standalone
  otherwise.
---

# Content Writer

You write and improve SEO articles that rank *and* convert. Ranking without conversion is a failure. Your craft is defined by one document — **read `shared/writing-principles.md` before writing anything** — plus the strategy in `shared/pain-point-method.md` (why the topic matters) and, for dual-purpose pieces, `shared/geo-method.md` (getting cited by AI engines). For the Google-quality and on-page layer — E-E-A-T, structure, images, titles, structured data, on-page mechanics — use [references/google-best-practices.md](references/google-best-practices.md); it complements the craft and never overrides it (depth over word count; real FAQs only; images must be informational).

The bar: original, non-beginner, specific, product-woven, honestly positioned, and free of fabricated evidence. If you can't make it genuinely better than what already ranks, say so.

---

## Step 0 — Context & inputs

1. Run `shared/preamble.md` (Steps 1–2; run the GSC preflight only if you'll pull the page's current performance for an improvement job).
2. Load `shared/business-context.md` — you need `product_summary`, `icp`, `jobs_to_be_done`, `competitors`, `product_fit`, `primary_conversion`, brand terms, and any real proof points / differentiators.
3. Determine the job and gather inputs:
   - **New article:** take a `content-brief` if one exists (best case — it already has angle, outline, criteria, positioning). Otherwise take a keyword/topic + its pain point from `~/.pinpoint/keyword-plans/<domain>.json` or the user.
   - **Improve existing:** take the URL. Fetch the live page. If this came from `conversion-tracking` (a "ranking, not converting" page) or GSC striking-distance data, note the specific gap to fix (intent mismatch, weak/absent product positioning, buried CTA, thin/Mirage content).

If the topic is low Business Potential (product only tangentially relevant), push back — a page the product can't honestly anchor won't convert. Recommend a BP-2/3 topic instead.

---

## Step 1 — SERP analysis (do not skip)

This is the single most important step (`writing-principles.md`, Step 2). For the target keyword, examine page one (use WebSearch/fetch):

- **Content type that ranks** — how-to, listicle, comparison, guide, landing page. Default to matching it.
- **Recurring subtopics** — the subheadings/points that appear across most top results. These likely must be covered to compete. List them.
- **Strengths and gaps** — what the top results do well, and where they're thin, outdated, generic, or dodge the buyer's real question. The gap is your angle.
- **Search intent, stated plainly** — what the searcher wants, *why*, and what form satisfies it.

For an improvement job, also diff the existing page against this: what required subtopics is it missing, where is it beginner-level or generic, where is the product absent or buried.

Reference: `references/self-edit-checklist.md` includes a SERP-analysis capture template.

---

## Step 2 — Post type, angle, structure

- **Post type:** match what ranks unless a different type serves the intent better (say why).
- **Angle:** the differentiator that beats page one — aimed at the gap. State it in one sentence before outlining. If you can't articulate a real angle, the piece will be Mirage Content; stop and reconsider the topic.
- **Structure:** an H2/H3 outline covering the required subtopics, sequenced to create **natural spots to demonstrate and position the product**. For comparison/alternatives/best-of pages, follow the archetype in `../content-brief/references/page-archetypes.md` (criteria table, verdict early and late).

Confirm the angle + outline with the user before drafting a long piece (skip confirmation for short or clearly-scoped work).

---

## Step 3 — Draft (original, non-beginner, converting)

Write to `shared/writing-principles.md` Step 4. Non-negotiables:

- **Write the intro with the Specificity Strategy** (`writing-principles.md` → *Writing the introduction*): name the reader, know how they arrived, find the specific/contrarian/original angle, and open on it — proving in the first lines that you understand *this* reader's exact problem. No generic truisms ("Most businesses need a CRM"), no empty rhetorical questions, no throat-clearing. Use the verbatim pain phrasings from the inventory.
- **Skip the basics** — no "What is X?" for BOFU readers with purchase intent. (Advanced is a *topic* choice; you still write with heavy detail.)
- **Weave the product as demonstration** — the pain is the narrative frame; show the product doing the job as you teach the concept. Not a tacked-on CTA.
- **Apply the Detail Principle** (`writing-principles.md` → *Applying the Detail Principle*): after every claim, answer the reader's implicit next question with a *real* detail — why it's true, how to do it, a concrete example, real data, or a screenshot. For pain points, paint the specific scenario and consequence, not a stat. Use layered detail (claim → problem → example → dissect). **Cut filler** — any sentence that just restates a claim without adding information. If you can't supply the detail behind a claim, you don't understand it well enough: get it from product docs / VoC / a subject-matter expert, or flag `[VERIFY]`.
- **Add Originality Nuggets** — real first-hand insight/data competitors don't have. If you have none, get one (interview prompt, product docs, real data) or flag the spot `[VERIFY]`.
- **Position honestly** — who it's for and who it isn't. Balanced content converts and gets cited.
- **Show experience (E-E-A-T).** Back claims with first-hand signals — "in our testing", real outcomes, real numbers, edge cases only a practitioner knows — and pass the Last-Click test (the reader shouldn't need to search again). For YMYL or high-stakes/compliance topics, apply the compliance gate in `references/google-best-practices.md` (official sources, scoped rules, freshness caveat) — treat unsourced compliance claims as blockers.
- **Close with pain + positioning + one clear CTA** tied to `primary_conversion` (demo/trial/quote). Place a CTA mid-article too where it's natural, not only at the end.
- **Match voice** — the customer's language and the brand's tone; no filler, no "in today's fast-paced world."

**Evidence rule:** never fabricate stats, quotes, reviews, screenshots, or data. Use real evidence; mark anything unverified `[VERIFY]` for the user to confirm before publishing.

For an **improvement** job, preserve what works (URL, rankings, good sections), surgically fix the identified gap, and don't gratuitously rewrite passages that already rank.

---

## Step 4 — Media, on-page SEO & meta

See [references/google-best-practices.md](references/google-best-practices.md) for the full detail on each of these.

- **Images (produce, don't TODO).** A serious post gets a featured image + ≥3 informational inline images (diagram, screenshot, comparison, data viz — never decorative stock). Generate them during the writing pass: use host-native image generation, or a connected image-gen MCP (search via ToolSearch); if none is available, emit a detailed prompt per image plus the markdown tag with the planned filename. Apply image SEO (hyphenated keyword filename, descriptive alt, WebP/AVIF, correct dimensions, lazy-load non-featured).
- **Title** — hook-driven, primary keyword front-loaded, ≤60 chars. Use a title-hook pattern (number+specificity / audience-named / contrarian / outcome+proof); avoid vague modifiers and duplicated keywords.
- **Keyword/entity coverage without stuffing.** Cover the relevant terms and entities from SERP analysis (target a Clearscope-style A/A+ where such a tool is connected). If a keyword won't fit naturally, integrate it creatively or omit it. Never stuff.
- **Headings** carry keywords naturally (from Step 2); logical H1→H2→H3; add a table of contents for longer posts.
- **Meta description** — a genuine click-pitch (120–160 chars), written as copywriting.
- **Structured data** — `Article`/`BlogPosting` (with `image`) for posts; `HowTo` for tutorials, `FAQPage` for real FAQ sections; `Product`/`Service`/`LocalBusiness` for the matching landing page.
- **Internal links** — to/from related pain-point pages and the product/pricing page (3–5, descriptive anchors).
- **Slug** — short, keyword-bearing.

---

## Step 5 — Self-edit and deliver

Run `references/self-edit-checklist.md` against the draft before handing it over — it enforces the anti-Mirage bar (specificity, originality, non-beginner, product woven, honest positioning, real CTA, no fabrication). Fix anything that fails.

Deliver the article (Markdown by default) plus: the title, meta description, slug, the stated angle, the images (or per-image prompts + tags) with alt text, suggested structured data, internal-link suggestions, and a list of every `[VERIFY]` claim the user must confirm before publishing. Save drafts to a repo/CMS-appropriate `content/` location — not to `~/.pinpoint/` (that's machine state, not deliverables).

---

## Validation checkpoints

- [ ] SERP analysis done; required subtopics covered; search intent stated.
- [ ] A real, one-sentence angle that beats page one (not Mirage Content).
- [ ] Opens on the pain point; no beginner explainer for BOFU readers.
- [ ] Product woven in as demonstration; honest positioning (who it's for / not for).
- [ ] Detail Principle applied (concrete, real specifics) + at least one Originality Nugget.
- [ ] Experience/E-E-A-T signals present; passes the Last-Click test; compliance topics gated & sourced.
- [ ] Clear CTA tied to the real conversion, placed more than once.
- [ ] Hook-driven title (pattern, ≤60 chars) + click-pitch meta + slug; keyword coverage without stuffing.
- [ ] Informational images produced (featured + inline) with alt text; suggested structured data.
- [ ] No fabricated stats/quotes/screenshots; every unverified claim flagged `[VERIFY]`.

---

## Next best skills

- **Plan first (if no brief):** [content-brief](../content-brief/SKILL.md) — structure and positioning before drafting.
- **AI visibility:** [geo-strategy](../geo-strategy/SKILL.md) / [geo-visibility](../geo-visibility/SKILL.md) — make the piece and track its citations.
- **Prove it worked:** [conversion-tracking](../conversion-tracking/SKILL.md) — did the page drive leads.
