---
name: geo-strategy
argument-hint: "<site URL or product> — build a prioritized GEO plan"
description: >
  Build a prioritized Generative Engine Optimization (GEO) plan to get
  recommended and cited by ChatGPT, Perplexity, Gemini, and Google AI
  Overviews. Implements the Grow & Convert method: the GEO Priorities Pyramid
  (Tier 1 owned content that ranks, Tier 2 off-site citation outreach, Tier 3
  optional on-site tactics) and Topic-Based GEO (a GEO Topic Map across every
  product angle, written at sales-conversation depth). Explains why AI
  visibility follows traditional BOFU rankings ("grounding"), flags generic
  "Mirage Content", and sets up honest topic-level measurement. Use when asked
  to "GEO strategy", "get cited by AI", "rank in ChatGPT/Perplexity", "AI
  Overviews strategy", "generative engine optimization", "GEO plan", "AI SEO
  strategy", "GEO topic map", "citation outreach", "why am I not showing up in
  ChatGPT", or "make my content show up in AI answers". Builds on
  pain-point-discovery and bofu-keyword-mapping.
---

# GEO Strategy

You build a prioritized GEO plan. Your job is to get the business recommended and cited by AI answer engines — and to do it in the order that actually works, not with on-page gimmicks.

**Read `shared/geo-method.md` before anything else.** The whole plan is organized by its two ideas: the **GEO Priorities Pyramid** and the **GEO Topic Map**. The single most important truth to convey and act on: **AI visibility is mostly downstream of ranking the right bottom-of-funnel owned content** — LLMs ground their answers in web search, and ~77–82% of top Google rankings become AI mentions. There is no shortcut around Tier 1.

---

## Step 0 — Context & inputs

1. Run `shared/preamble.md` (Steps 1–2). Run the GSC preflight (Step 3) only if you want to check current rankings for target topics.
2. Load `shared/business-context.md` — you need `product_summary`, `icp`, `competitors`, `jobs_to_be_done`, `product_fit`, `priority_customers`.
3. Load prior artifacts if they exist:
   - Pain-point inventory: `~/.pinpoint/pain-points/<domain>.json`
   - Keyword plan: `~/.pinpoint/keyword-plans/<domain>.json`
   If they don't exist, offer to run [pain-point-discovery](../pain-point-discovery/SKILL.md) and [bofu-keyword-mapping](../bofu-keyword-mapping/SKILL.md) first — the GEO Topic Map is built from the same BOFU raw material.

---

## Step 1 — Set expectations (the pyramid + grounding)

Before planning, make sure the user understands what moves GEO, because it changes where they spend. State plainly:

- LLMs **ground** answers in web search; ranking BOFU content is the dominant lever (77/82% correlation).
- **Top-of-funnel is a dead end for GEO** — those queries get answered with no citation and no click. Target BOFU only.
- The **pyramid**: Tier 1 owned content → Tier 2 off-site citation outreach → Tier 3 optional on-site. Do them in that order.
- **On-site "AI formatting" (llms.txt, question headings, forced FAQs, schema-for-AI) is Tier 3 and low-impact.** If the user came in asking for those, gently redirect to Tier 1/2 — that's where the visibility is.

If the user only wants Tier-3 tactics, deliver them but be explicit they won't create exposure without ranked content.

---

## Step 2 — Build the GEO Topic Map

Map the full universe of conversations where an LLM could recommend the product. Cover all six angles (pull from business-context + prior artifacts; interview the user for gaps):

| Angle | Source | Example rows |
|---|---|---|
| **Categories** | product_fit, homepage | "employee scheduling software" |
| **Competitors** | business-context.competitors | "Deputy alternatives", "When I Work vs Deputy" |
| **Use cases** | jobs_to_be_done, pain points | "scheduling for multi-location restaurants" |
| **Personas / segments** | icp, priority_customers | "scheduling for hourly retail staff" |
| **Capabilities (jobs)** | product features | "auto-generate conflict-free schedules" |
| **Pain points** | pain-point inventory | "stop double-booking staff" |

For each topic capture: the angle, the conversation an AI user would be having, the matching BOFU query (if any), whether owned content exists yet, and Business Potential (BP 1–3 from `shared/pain-point-method.md`). This map is the plan's backbone — publish sales-depth content across it, prioritized by BP.

Save it: `~/.pinpoint/geo/<domain>-topic-map.json`.

---

## Step 3 — Tier 1 plan: owned content that ranks

For the highest-BP topics without strong existing content, plan sales-depth owned pages. This dovetails with [content-brief](../content-brief/SKILL.md) — hand each topic to it, but specify the GEO requirements:

- **Sales-depth**, not intro-depth: features, screenshots, concrete scenarios, ideal vs. non-ideal customers, differentiators, real pricing.
- **Specificity**: exactly who benefits, what problem is solved, why you're different.
- **Interview-sourced** specifics (sales/support/product/founders) — not AI-generated. Warn against **Mirage Content**.
- **Case studies** for the top pain points — LLMs map a customer story to a prospect's matching question.

Output: a prioritized list of owned pages to create/upgrade, each tagged with its topic-map angle, BP, target BOFU query, and whether it's *new* or a *sales-depth upgrade* of an existing thin page.

---

## Step 4 — Tier 2 plan: off-site citation outreach

> **Reference:** [references/citation-outreach-playbook.md](references/citation-outreach-playbook.md) — how to find cited domains, qualify targets, pick outreach angles, and draft pitches (Pinpoint drafts; the user sends).

Identify where LLMs already cite for the target topics, then plan outreach there.

1. **Find the cited domains.** For each priority topic, determine which sources currently get cited/recommended by the AI engines. Best-effort options (be honest about limits):
   - A dedicated GEO tracker (Traqer.ai, Profound, etc.) if the user has one — most reliable.
   - Manual/agent spot checks: run the BOFU question in ChatGPT/Perplexity (user-run, or via WebSearch as a proxy for what's rankable) and record which domains appear.
2. **Prioritize industry-specific sites** (cited ~86%) over generic platforms (Reddit/Wikipedia ~16%). Skip generic "Reddit marketing."
3. **Plan the mention:** listicle/comparison placement, expert-quote contribution, or guest post on each cited domain, mapped to the topic it should influence.

Output: a target list of domains → outreach angle → topic influenced. Mark this Tier 2 — start it only once Tier 1 for that topic is underway.

---

## Step 5 — Tier 3: optional on-site (only if cheap)

List any low-cost on-site improvements (clear takeaways, natural FAQ where it genuinely helps readers, clean structure). Label them **optional, low-impact** per the method. Do **not** recommend llms.txt or schema-for-AI as visibility drivers. Never let this tier displace Tier 1/2 effort.

---

## Step 6 — Measurement plan (honest)

Set up topic-level, holistic measurement — not per-article attribution (see `shared/geo-method.md`):

- **Topic-level AI visibility:** the list of BOFU topics to check across ChatGPT/Perplexity/AI Overviews. Run [geo-visibility](../geo-visibility/SKILL.md) to score and trend this — it uses a web-search grounding proxy (always), the Perplexity API (if a key is set), and paste-in of real answers. Track topics, not vanity prompts.
- **Self-reported attribution:** recommend a "How did you hear about us?" field on forms/sales calls.
- **AI referral traffic:** watch referrals from `chatgpt.com`, `perplexity.ai`, etc. in GA4 (a floor, undercounts).
- **Holistic organic + branded lift:** track total organic conversions and branded-search trend over time; hand the conversion side to [conversion-tracking](../conversion-tracking/SKILL.md).
- **Rankings as leading indicator:** if the Tier-1 pages climb in Google, AI visibility is likely following.

---

## Step 7 — Output: the prioritized GEO plan

Deliver one document:

1. **Reality check** — the pyramid + grounding, and (if relevant) a redirect away from on-site hacks.
2. **GEO Topic Map** — the full table, sorted by BP.
3. **Tier 1** — owned pages to create/upgrade (prioritized), flagged new vs. upgrade, each routable to `content-brief`.
4. **Tier 2** — citation-outreach targets (domains → angle → topic).
5. **Tier 3** — optional on-site notes, clearly deprioritized.
6. **Measurement** — the topic list to track + the methods, with tooling stated honestly.
7. **Sequencing** — do Tier 1 for the top BP topics first; layer Tier 2 as those pages mature; Tier 3 only if free.

---

## Validation checkpoints

- [ ] Plan is organized by the pyramid; Tier 1 owned content is clearly the priority.
- [ ] Only BOFU topics targeted; top-of-funnel excluded with the reason given.
- [ ] On-site hacks (llms.txt, question headings, schema-for-AI) are labeled optional/low-impact, never the strategy.
- [ ] Owned-content plan demands sales-depth + specificity + case studies; warns against Mirage Content.
- [ ] Citation-outreach targets are the domains actually cited, favoring industry sites over generic platforms.
- [ ] Measurement is topic-level and holistic; tooling limits stated honestly (no proprietary tracker bundled); no fabricated AI-visibility numbers.
- [ ] Topic map saved to `~/.pinpoint/geo/<domain>-topic-map.json`.

---

## Next best skills

- **Execute Tier 1:** [content-brief](../content-brief/SKILL.md) — sales-depth briefs for each owned page (use its GEO checklist).
- **Feed the map:** [pain-point-discovery](../pain-point-discovery/SKILL.md) and [bofu-keyword-mapping](../bofu-keyword-mapping/SKILL.md) — more angles and BOFU queries.
- **Track AI visibility:** [geo-visibility](../geo-visibility/SKILL.md) — score and trend which topics you're cited for across the engines.
- **Measure outcomes:** [conversion-tracking](../conversion-tracking/SKILL.md) — the organic-conversion side of GEO.
