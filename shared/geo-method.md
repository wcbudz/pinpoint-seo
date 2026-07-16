# The Pinpoint GEO Method — Prioritized, Topic-Based GEO

Shared strategic reference for Generative Engine Optimization (getting recommended and cited by ChatGPT, Perplexity, Gemini, Google AI Overviews). Every GEO-related skill reads this. It is a faithful implementation of the GEO approach developed by **Grow & Convert** (Prioritized GEO + Topic-Based GEO). Pinpoint is an independent implementation and is not affiliated with or endorsed by Grow & Convert; their tracking tool (Traqer.ai) is theirs, not bundled here.

The one-line thesis: **GEO is not a separate channel with its own hacks — it is pain-point SEO whose owned content ranks well enough that LLMs cite it when they ground their answers.** Get the fundamentals right and AI visibility largely follows.

---

## Why GEO ≈ ranked BOFU content (grounding)

LLMs **ground** their answers by searching the live web, especially for product-recommendation questions where training data is stale. Whatever ranks for those queries in Google/Bing is what the LLM sees, synthesizes, and cites. G&C's data on the correlation:

- **~77% of first-page Google rankings** produce an AI mention.
- **~82% for top-3 positions.**
- Higher domain authority correlates with more AI mentions.

Consequence: **traditional Google ranking is the dominant GEO lever.** There is no shortcut that beats "rank the right BOFU page." On-page "AI formatting" does not create exposure if the page isn't ranked.

---

## Bottom-of-funnel only

Top-of-funnel informational queries ("what is content marketing") get answered *inside* the LLM with no citation and no click — zero brand visibility, zero traffic. **BOFU / product-comparison queries** ("best X for Y", "X alternatives", "how to [job your product does]") trigger the LLM to web-search for current product info — and that's where it cites and recommends brands.

So GEO targets the exact same six BOFU categories as `shared/pain-point-method.md`. If a topic wouldn't earn a customer in classic search, it won't earn an AI recommendation either.

---

## The GEO Priorities Pyramid

All GEO tactics sort into three tiers. Work top-down; do not spend on a lower tier while a higher one is unfinished.

```
        ┌─────────────────────────────┐
Tier 3  │  On-site tactics (OPTIONAL) │   understanding, low impact
        ├─────────────────────────────┤
Tier 2  │  Off-site brand mentions    │   exposure (booster)
        │  — citation outreach / PR   │
        ├─────────────────────────────┤
Tier 1  │  Owned content that RANKS   │   exposure (foundation)
        │  — BOFU, sales-depth        │
        └─────────────────────────────┘
```

Every tactic works through one of **two mechanisms**:

- **Exposure** — making your brand discoverable to LLMs (Tier 1 + Tier 2). This is what actually gets you cited.
- **Understanding** — helping an LLM comprehend content it already found (Tier 3). Marginal, because LLMs already parse natural language well.

### Tier 1 — Owned content (the foundation, ~most of the work)

BOFU content on your own site that ranks in traditional search. Narrative control, dual benefit (SEO traffic *and* AI citation), and resilience to any single platform's algorithm shifts. This is where the program lives. Requirements:

- **Sales-depth, not intro-depth.** Write at the depth of a real sales conversation: specific features, screenshots, concrete scenarios, ideal vs. non-ideal customers, differentiators, pricing reality. Beginner guides don't give an LLM anything specific to recommend.
- **Specificity is the product.** State exactly *who* benefits, *what* problem is solved, and *why you're different*. Generic = invisible.
- **Interview-sourced, not AI-generated.** Extract the specifics from sales, support, product, and founders. (See "Mirage Content" below.)
- **Case studies.** LLMs connect a story of your product solving someone's problem to a prospect asking about that same problem. Case studies are dense with the pain→solution specificity LLMs latch onto.

### Tier 2 — Off-site brand mentions (the booster)

"Digital PR" / **citation outreach**: earn mentions on the domains LLMs *actually cite* for your target queries — not generically popular sites.

- Identify the sources the AI engines cite for each target query (see measurement), then pursue mentions there: listicle/comparison placements, expert-quote contributions, guest posts.
- **Industry-specific sites are cited ~86% of the time** in product queries vs. ~16% for generic platforms (Reddit/Wikipedia/Forbes). Targeted citation outreach beats generic "Reddit marketing."

### Tier 3 — On-site tactics (optional, low priority)

llms.txt, question-shaped headings, forced FAQ sections, "key takeaways" blocks, schema markup "for AI." In G&C's testing these made **no measurable difference** — they aid *understanding*, not *exposure*, and LLMs already read prose fine. Do them if cheap and they help human readers; **never prioritize them over Tier 1/2, and never claim they're the GEO strategy.** Notably, `llms.txt` has no evidence of being consumed by major engines.

---

## Topic-Based GEO and the GEO Topic Map

AI search can't be targeted keyword-by-keyword because of **invisible prompts**: users don't type their full context ("I'm a 20-person agency already using X"), yet the LLM infers it from chat history and personalizes the answer. Identical prompts yield different results per user. You can't optimize for a prompt you can't see.

The answer is to **teach the LLM everything about your product across every angle** so it can recommend you in whatever conversation arises. That map is the **GEO Topic Map** — the full universe of conversations where an LLM could recommend you:

1. **Product categories** you belong to
2. **Competitors** (for comparison/alternatives conversations)
3. **Use cases** (each distinct scenario)
4. **Target personas / segments**
5. **Capabilities ("jobs")** your product does
6. **Pain points** you solve

You then publish sales-depth owned content across that map, and track visibility at the **topic** level (not the individual prompt level).

---

## "Mirage Content" — the anti-pattern

Generic, AI-generated, undifferentiated content that looks like coverage but gives an LLM nothing specific to recommend. It ranks poorly, reads like every competitor, and earns no citations. The fix is the opposite of volume: fewer pages, each with real interview-sourced specificity, proof, and differentiation.

---

## Measuring GEO (honestly)

There is no clean per-article attribution for AI-driven demand — users often act on an AI recommendation by landing on your homepage or searching your brand name, not by clicking the cited article. Measure holistically:

1. **Topic-level AI visibility** — for each BOFU topic *you* define, check whether you're mentioned/cited across ChatGPT, Perplexity, and Google AI Overviews, and whether that's growing. This needs either a dedicated tracking tool (Traqer.ai, Profound, etc. — not bundled with Pinpoint) or best-effort manual/agent-run spot checks. Track topics, **not** vanity prompt-level metrics.
2. **Self-reported attribution** — add "How did you hear about us?" to forms and sales calls. Often the most honest AI signal you'll get.
3. **AI referral traffic** — referrals from `chatgpt.com`, `perplexity.ai`, etc. in analytics (undercounts, but a floor).
4. **Holistic organic conversions** — track total organic conversions and branded-search lift over time rather than crediting one page. AI discovery frequently surfaces later as branded organic traffic.
5. **Traditional rankings** — still a leading indicator, given the 77/82% correlation. If the BOFU page is climbing in Google, AI visibility is likely following.

---

## What Pinpoint's GEO work will and won't do

- **Will:** build the GEO Topic Map, prioritize via the pyramid, brief/plan sales-depth owned content and case studies, identify citation-outreach targets, and set up honest topic-level measurement.
- **Won't:** promise AI visibility from on-site formatting hacks, generate Mirage Content, fabricate stats/quotes/citations, or report per-article AI attribution as if it were precise. And it won't bundle a proprietary tracking tool — it will name the real options and offer best-effort manual checks.
