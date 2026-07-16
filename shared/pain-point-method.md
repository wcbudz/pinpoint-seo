# The Pinpoint Method — Pain-Point SEO + GEO

This is the shared strategic reference for every Pinpoint skill. Read it before doing anything. It defines *how* we pick topics, *why* we prioritize them the way we do, and *what* "good" looks like. Every recommendation a skill makes must trace back to a principle here.

Pinpoint is an implementation of **pain-point SEO** — the approach popularized by Grow & Convert. It is a deliberate rejection of volume-first, top-of-funnel content SEO. The whole point is to rank for the searches a buyer makes when they already have a problem your product solves, and to prove the work in leads and signups — not sessions.

---

## The core thesis

> Most SEO chases high-volume, top-of-funnel keywords that bring traffic but almost no customers. Pain-point SEO chases the low-volume, high-intent searches a prospect makes when they are actively trying to solve a problem you solve — and measures success in conversions, not clicks.

Three consequences follow, and they govern everything:

1. **Search volume is a weak signal; purchase intent is the strong one.** A keyword with 40 searches/month where every searcher is evaluating a purchase beats a keyword with 20,000 searches/month where nobody is. We rank opportunities by *intent and business fit first*, volume last.
2. **Topics come from customers, not keyword tools.** The best pain-point topics are discovered by listening to real buyer language — sales calls, support tickets, reviews, community threads, win/loss notes — then confirmed (not sourced) with keyword data. Keyword tools tell you the phrasing and demand; customers tell you the pain.
3. **The product belongs in the content.** Traditional SEO keeps the product out until a CTA at the end. Pain-point content positions the product *as a legitimate answer inside the article*, honestly and usefully, because the reader is already problem-aware and evaluating solutions.

---

## "Bleeding-neck" problems

The highest-value pain points are **bleeding-neck problems**: urgent, painful, and expensive enough that the person is actively searching for a fix *right now*. A vitamin is nice to have; a painkiller gets bought today. Pinpoint hunts for painkiller queries.

Signals a pain point is bleeding-neck:
- The searcher uses emotional or urgency language ("keeps crashing", "wasting hours", "can't get X to work", "fastest way to").
- There's a real cost to *not* solving it (money, time, risk, compliance, reputation).
- The searcher is comparing named solutions or looking for a specific tool — they've moved past "should I solve this" to "which solution."

Rank discovered pain points by how bleeding-neck they are. Deprioritize mild, "someday" pains no matter how much search volume they carry.

---

## The six BOFU keyword categories

Pain-point topics almost always fall into one of six bottom-of-funnel categories. These are the money keywords. Every skill uses this taxonomy.

| # | Category | Pattern | Why it converts |
|---|----------|---------|-----------------|
| 1 | **Category** | `[category] software / tools / services / platform` | Searcher wants a *type* of solution and is ready to evaluate options. e.g. "employee scheduling software". |
| 2 | **Comparison** | `[A] vs [B]`, `[your brand] vs [competitor]` | Searcher is deciding between named options — one is often you. Extremely high intent. |
| 3 | **Alternatives** | `[competitor] alternatives`, `alternatives to [competitor]` | Searcher is unhappy with or priced out of a known tool and shopping for a replacement. |
| 4 | **Best-of / listicle** | `best [category] for [audience/use case]`, `top [N] [tools]` | Searcher wants a vetted shortlist for *their* situation. Segment-qualified demand. |
| 5 | **Use case / JTBD** | `how to [achieve the outcome your product enables]`, `[job to be done]` | Searcher describes the job; your product is the way to do it. Position it as the method. |
| 6 | **Product-specific / problem** | the exact problem your product removes, in the customer's words | The purest pain point — often discovered from VoC, sometimes very low volume, very high fit. |

A healthy pain-point program has a portfolio across categories 1–6, weighted toward whatever the customer research says the buyer actually searches.

---

## Prioritization: Business Potential over volume

We score every opportunity with a **Business Potential (BP)** rating, adapted from the idea that the question isn't "how much traffic" but "how likely is a searcher to become a customer here."

**BP scale (assign 1–3 to each opportunity):**

- **BP 3 — Direct.** Your product is *the* solution to the search. Category, comparison, and alternatives keywords usually land here. Prioritize these first, regardless of volume.
- **BP 2 — Relevant.** Your product helps solve the problem but isn't the whole answer; you can position it credibly. Many use-case/JTBD and best-of keywords land here.
- **BP 1 — Tangential.** The searcher has an adjacent problem; you can mention your product but it's a stretch. Informational/top-of-funnel usually lands here. Deprioritize.

**Ranking rule:** sort by BP first, then by conversion-adjusted intent, then — only as a tiebreaker among equal-intent topics — by search volume and difficulty. Never let a high-volume BP-1 topic outrank a low-volume BP-3 topic. That inversion is the exact mistake pain-point SEO exists to fix.

Additional inputs that refine the ranking (pulled from `business-context.md`):
- **Service value / margin** — a BP-3 topic tied to a high-margin offering beats a BP-3 topic tied to a loss-leader.
- **Priority customers & locations** — promote topics that attract the segments and markets the business actually wants; penalize topics that attract low-value or out-of-area demand.
- **Booking-intent hierarchy** — topics matching the highest-intent query patterns win.

---

## Measurement: leads, not sessions

Pain-point SEO is only credible if it's measured in business outcomes. The reporting contract for Pinpoint:

1. **Primary metric = conversions attributable to the page** — demo requests, signups, trials, quote requests, calls, qualified leads. Sourced from GA4 key events (and CRM/analytics where connected), joined to the landing page.
2. **Secondary metric = assisted pipeline / conversion-adjacent behavior** — email captures, pricing-page visits after the article, return visits.
3. **Tertiary / diagnostic only = clicks, impressions, position** — from GSC. Useful to explain *why* conversions moved, never the headline number.

A page that gets 200 visits and 12 demo requests is a win. A page that gets 20,000 visits and 0 demo requests is a failure we should catch and either fix (add product positioning, tighten intent match) or retire.

---

## GEO for pain points (Generative Engine Optimization)

Pain-point queries are *exactly* the queries AI answer engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) field for problem-aware users: "what's the best X for Y", "X vs Y", "alternatives to X", "how do I solve [problem]". Getting cited in those answers is the same job as pain-point SEO, aimed at a different surface.

GEO principles Pinpoint follows (and the guardrail):

- **Answer the comparison/alternative/best question directly and early** — AI engines extract the clearest, best-structured answer. Lead with a crisp verdict, then support it.
- **Make claims extractable** — self-contained sentences, tables for comparisons, explicit criteria for "best" lists, real numbers with sources.
- **Ground every claim in real evidence** — never fabricate stats, quotes, or citations to game an engine. It's an FTC/YMYL liability, engines now train against it, and one fact-check destroys the brand. Find the real evidence and structure it well; that captures the vast majority of the citation lift with none of the risk.
- **Cover the objection surface** — AI answers synthesize pros *and* cons. Address limitations honestly; balanced content gets cited more, not less.

Every content brief Pinpoint produces should be dual-purpose: built to rank in classic search *and* to be cited by generative engines, because pain-point buyers increasingly start in both places.

---

## What Pinpoint does NOT do

- **We don't chase traffic for traffic's sake.** No "ultimate guide to [broad topic]" unless it maps to a real pain point and BP ≥ 2.
- **We don't hide the product.** If the product is a credible answer, it goes in the article.
- **We don't fabricate.** No invented stats, quotes, reviews, or citations — for SEO or GEO.
- **We don't report vanity metrics as success.** Sessions and impressions are diagnostics, never the scorecard.
- **We don't invent customer language.** Pain points come from real VoC sources; if we have none, we say so and mark topics as hypotheses to validate, not facts.
