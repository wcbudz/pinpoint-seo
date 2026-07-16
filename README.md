# Pinpoint

**Pain-point SEO + GEO for AI coding agents.** Find the searches your buyers make when they're ready to solve a problem you solve — and win them, in classic search *and* in AI answer engines.

Pinpoint is a host-agnostic plugin (Claude Code, Codex, Hermes) that implements **pain-point SEO** — the method popularized by [Grow & Convert](https://www.growandconvert.com/). Instead of chasing high-volume, top-of-funnel traffic that never converts, Pinpoint mines your real customer language, targets the bottom-of-funnel searches a ready-to-buy prospect actually makes, gets you recommended by ChatGPT/Perplexity/AI Overviews, and measures the work in **leads and signups — not sessions.**

Free, open-source, MIT-licensed. It's a set of AI-agent *skills* — there's no app to run; you talk to your agent and it executes the playbooks.

---

## Contents

1. [Why pain-point SEO](#why-pain-point-seo)
2. [How Pinpoint works](#how-pinpoint-works)
3. [Install](#install)
4. [Connect your data](#connect-your-data)
5. [The workflow, end to end](#the-workflow-end-to-end)
6. [The seven skills in depth](#the-seven-skills-in-depth)
   - [1. pain-point-discovery](#1-pain-point-discovery)
   - [2. bofu-keyword-mapping](#2-bofu-keyword-mapping)
   - [3. content-brief](#3-content-brief)
   - [4. content-writer](#4-content-writer)
   - [5. geo-strategy](#5-geo-strategy)
   - [6. geo-visibility](#6-geo-visibility)
   - [7. conversion-tracking](#7-conversion-tracking)
7. [The methods behind it](#the-methods-behind-it)
8. [Where Pinpoint stores things](#where-pinpoint-stores-things)
9. [Configuration](#configuration)
10. [Command-line scripts](#command-line-scripts)
11. [FAQ & honesty notes](#faq--honesty-notes)
12. [Credit & license](#credit--license)

---

## Why pain-point SEO

Most SEO chases keywords with big search volume. Those visitors read one article and leave. Pain-point SEO does the opposite:

- **Purchase intent over volume.** A keyword with 40 searches/month where every searcher is evaluating a purchase beats one with 20,000 searches where nobody is. Pinpoint ranks opportunities by intent and business fit first, volume last.
- **Topics from customers, not keyword tools.** The best topics come from how real buyers describe their problems — sales calls, support tickets, reviews, Reddit. Keyword tools only confirm the demand.
- **The product belongs in the content.** The reader is already problem-aware and comparing solutions. Pinpoint pages position your product honestly, inside the article.
- **Measured in conversions.** Leads and signups are the scorecard. Clicks and rankings are diagnostics.

This works for **GEO** (Generative Engine Optimization) too: pain-point queries like "X vs Y", "best X for Y", and "alternatives to X" are exactly what ChatGPT, Perplexity, and Google AI Overviews answer for problem-aware buyers — and because LLMs *ground* their answers in web search, ranking those pages is what gets you cited.

---

## How Pinpoint works

Pinpoint ships as **skills** — self-contained playbooks your AI agent reads and executes. You invoke them by name (`/pinpoint:<skill>` in Claude Code) or just by describing what you want; the agent routes to the right skill via [`AGENTS.md`](AGENTS.md).

Under the hood:

- **Skills** live in [`skills/`](skills/) — one folder per capability, each with a `SKILL.md` the agent follows.
- **Shared strategy** lives in [`shared/`](shared/) — the pain-point and GEO methods, plus auth/setup and your cached business profile.
- **Python scripts** in [`scripts/`](scripts/) do the real API work (Google Search Console, GA4, PageSpeed, Perplexity) using your local `gcloud` auth and keys.
- **Local state** is cached under `~/.pinpoint/` so the agent doesn't re-ask the same questions every run. Nothing is committed to the repo.

Everything degrades gracefully: connect nothing and Pinpoint still runs on your input + web research (and labels estimates as estimates); connect GSC/GA4/Ahrefs and it gets quantitative.

---

## Install

### Claude Code

```
/plugin marketplace add wcbudz/pinpoint-seo
/plugin install pinpoint@wcbudz
```

Verify with `/plugin` (list installed). Claude Code reads [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) directly, so all seven skills become available as `/pinpoint:<name>`.

### Codex, Hermes, or any other agent

Point the host at this repo — it reads [`AGENTS.md`](AGENTS.md) and routes your intents to the skills:

```bash
git clone https://github.com/wcbudz/pinpoint-seo.git
cd pinpoint-seo
# Codex:  codex --workspace .
# Hermes: hermes init --workspace .
```

Full per-host steps: [INSTALL_FOR_AGENTS.md](INSTALL_FOR_AGENTS.md).

---

## Connect your data

All integrations are **optional**. Skills prompt you to connect what they need on first run, and tell you plainly when a data source is missing rather than silently guessing.

| Source | Used by | What it adds | How to connect |
|--------|---------|--------------|----------------|
| **Google Search Console** | conversion-tracking, bofu-keyword-mapping, geo-strategy | Real rankings, clicks, impressions, striking-distance queries | First run triggers a `gcloud` login; Pinpoint auto-enables the Search Console API |
| **Google Analytics 4** | conversion-tracking | The conversion numbers (demos, signups, leads) | Same Google auth; pick your GA4 property and key event |
| **Ahrefs** (MCP) | bofu-keyword-mapping | Search volume, keyword difficulty, competitor rankings | Connect the Ahrefs MCP server in your host |
| **Intercom / HubSpot / Slack / Notion** (MCP) | pain-point-discovery | Voice-of-customer from your own support/sales data | Connect the relevant MCP server in your host |
| **Perplexity API key** | geo-visibility | Real web-grounded AI answers with citations | Put `PERPLEXITY_API_KEY` in `~/.pinpoint/.env` |
| **PageSpeed API key** (optional) | scripts | Higher PageSpeed quota | `PAGESPEED_API_KEY` in `~/.pinpoint/.env` |

First run also builds a **business profile** (ICP, competitors, conversion event, voice-of-customer sources) cached to `~/.pinpoint/business-context/<domain>.json`. Every skill reuses it, so you answer those questions once. Say *"refresh business context"* to update it.

---

## The workflow, end to end

The seven skills form a loop. Run them in order for a brand-new program, or jump in anywhere for a one-off.

```
  pain-point-discovery                  ← mine customer language into ranked pains
          │
          ▼
  bofu-keyword-mapping                  ← pains → prioritized BOFU keywords
          │
          ├──────────────┐
          ▼              ▼
   content-brief     geo-strategy       ← plan the page  /  plan AI visibility
          │              │
          ▼              ▼
   content-writer   geo-visibility      ← write/improve  /  track AI citations
          │              │
          ▼              │
   (publish pages) ◄─────┘
          │
          ▼
  conversion-tracking                   ← score pages by leads, double down / fix
          │
          └──────────────► back to bofu-keyword-mapping (expand what converts)
```

A typical first pass, in your agent:

```
You:  /pinpoint:pain-point-discovery
      Here are 40 support tickets [pasted]. Also mine Reddit for our category.

You:  /pinpoint:bofu-keyword-mapping        # turns the pains into ranked keywords
You:  /pinpoint:content-brief               # brief the top "quick win" page
You:  /pinpoint:content-writer              # write the full article from the brief
You:  /pinpoint:geo-strategy                # build the GEO plan around the same topics
      ... publish pages ...
You:  /pinpoint:geo-visibility              # are we getting cited yet?
You:  /pinpoint:conversion-tracking         # which pages actually drive leads?
```

---

## The seven skills in depth

Each skill can be invoked by its slash command (`/pinpoint:<name>`) or by describing the task in natural language. All examples below are illustrative.

### 1. pain-point-discovery

**Invoke:** `/pinpoint:pain-point-discovery` · *"find what my customers actually search for", "mine my reviews/tickets for SEO topics", "voice of customer research"*

**What it does.** Mines real customer language into a ranked inventory of bottom-of-funnel, problem-aware topics — the core of pain-point SEO. It pulls from four voice-of-customer sources and uses whatever you have:

1. **Manual paste / file drop** — sales-call transcripts, support tickets, review exports, survey CSVs (highest-quality signal).
2. **Public web mining** — Reddit, Quora, forums, G2/Capterra/Trustpilot, app-store reviews.
3. **Connected MCP tools** — Intercom, HubSpot, Slack, Notion, if authorized.
4. **Ahrefs corroboration** — confirm a discovered pain has real search demand.

**Inputs.** Your product URL + business profile, plus any VoC you can provide. With no VoC, it proceeds on web mining + Ahrefs and clearly labels results as *hypotheses to validate*.

**Output.** A ranked pain-point inventory — each pain point with its verbatim customer phrasings, evidence count/sources, urgency ("bleeding-neck") score, Business Potential, and likely keyword category. Saved to `~/.pinpoint/pain-points/<domain>.json`.

```
Pain-Point Inventory for acme.com

 #  Pain point                                 BP  Bleeding-neck  Evidence         Category
 1  Scheduling takes hours, still has conflicts  3  █████ 5       11 (tickets/rd)  category
 2  Can't see labor cost while scheduling        3  ████  4        7 (tickets)     use-case
 3  Staff miss shift-change notifications        2  ███   3        5 (reddit)      product

Strongest play: the scheduling-conflict pain is BP-3 and bleeding-neck —
customers literally say "double-booked again." Attack it first.
```

**Next:** `bofu-keyword-mapping`.

---

### 2. bofu-keyword-mapping

**Invoke:** `/pinpoint:bofu-keyword-mapping` · *"map keywords", "high-intent keywords", "comparison / alternatives keywords", "which keywords convert"*

**What it does.** Turns pain points into a prioritized set of bottom-of-funnel keywords across the six pain-point categories, then ranks them by **Business Potential and intent — never by volume.**

| Category | Pattern | Example |
|---|---|---|
| Category | `[category] software/tool` | "employee scheduling software" |
| Comparison | `[A] vs [B]` | "When I Work vs Deputy" |
| Alternatives | `[competitor] alternatives` | "Deputy alternatives" |
| Best-of | `best [category] for [segment]` | "best scheduling app for restaurants" |
| Use-case / JTBD | `how to [outcome]` | "how to make a conflict-free staff schedule" |
| Product-specific | the pain, verbatim | "stop double booking staff" |

**Inputs.** The pain-point inventory + your competitors (for comparison/alternatives keywords). Corroborates demand/difficulty with Ahrefs and GSC striking-distance data *if connected* — otherwise labels volume as estimated.

**Output.** Keywords clustered into buildable pages, bucketed **Quick wins → Core → Supporting → Skip**, each tagged with page type, primary/secondary keywords, the pain it answers, and priority. Saved to `~/.pinpoint/keyword-plans/<domain>.json`.

**Next:** `content-brief` (write the pages) and/or `geo-strategy` (plan AI visibility).

---

### 3. content-brief

**Invoke:** `/pinpoint:content-brief` · *"brief for [competitor] alternatives", "outline a comparison page", "write this page to convert"*

**What it does.** Produces a conversion-first brief (or a full draft) for a pain-point page, using the archetype that fits the keyword cluster:

- **Comparison** (`X vs Y`) · **Alternatives** (`[competitor] alternatives`) · **Best-of** (`best X for Y`) · **Category/solution** · **Use-case/JTBD**

Unlike traditional SEO briefs, these **position your product honestly inside the content**, are built to convert (CTAs tied to your real conversion event, objection handling), and are written at **sales-conversation depth**. They're dual-purpose for GEO — but honest about what actually earns AI citations (substance and ranking, not on-page hacks; see [geo-checklist](skills/content-brief/references/geo-checklist.md)).

**Inputs.** A page cluster from the keyword plan (or a topic you name) + your business profile. If a topic is low Business Potential, the skill pushes back rather than briefing a page that won't convert.

**Output.** A brief with targeting, angle/positioning, full heading outline, evaluation criteria + comparison table spec, conversion elements, real-evidence checklist (unverified claims flagged `[VERIFY]`), GEO structuring, and meta. Optionally, the full draft. Reference: [page-archetypes.md](skills/content-brief/references/page-archetypes.md).

**Next:** `content-writer` to draft it; then `geo-visibility` and `conversion-tracking` after publishing.

---

### 4. content-writer

**Invoke:** `/pinpoint:content-writer` · *"write a blog post/article", "draft content for [keyword]", "write this comparison page", "improve/rewrite this page to convert"*

**What it does.** Writes — or improves — the full article, following Grow & Convert's content-writing craft ([shared/writing-principles.md](shared/writing-principles.md)). Its five steps:

1. **Business-value keyword** — starts from a pain point / BOFU keyword (or a `content-brief`).
2. **SERP analysis** (the #1 step) — reads page one for the target keyword to find the ranking post type, the required subtopics, the gaps, and the true search intent.
3. **Post type, angle, structure** — matches what ranks unless intent says otherwise; commits to a one-sentence differentiating **angle** that beats page one.
4. **Draft** — original, **non-beginner** content that leads with the pain point, weaves the product in *as demonstration*, applies the **Detail Principle** (concrete real examples, data, screenshots) and **Originality Nuggets**, positions honestly, and closes with a real CTA.
5. **On-page + meta** — natural keyword/entity coverage (no stuffing), a keyworded title, and a click-pitch meta description.

It runs a **self-edit checklist** ([self-edit-checklist.md](skills/content-writer/references/self-edit-checklist.md)) before delivering — the "Mirage test": *could only your company have written this?* It never ships generic fluff and **never fabricates** stats, quotes, or screenshots (unverified claims are flagged `[VERIFY]`).

**Inputs.** A `content-brief` (best), or a keyword + pain point; for improvements, the live URL (e.g. a "ranking, not converting" page from `conversion-tracking`).

**Output.** The finished article (Markdown), plus title, meta description, slug, the stated angle, internal-link suggestions, and the list of `[VERIFY]` items to confirm before publishing. Drafts save to your `content/` workflow, not `~/.pinpoint/`.

**Next:** publish, then `geo-visibility` and `conversion-tracking`.

---

### 5. geo-strategy

**Invoke:** `/pinpoint:geo-strategy` · *"GEO strategy", "get cited by AI", "rank in ChatGPT/Perplexity", "AI SEO strategy", "GEO topic map"*

**What it does.** Builds a prioritized plan to get recommended by AI answer engines, organized by the **GEO Priorities Pyramid**:

- **Tier 1 — Owned content (foundation):** BOFU pages that rank in Google. This is ~most of the work; ~77–82% of top Google rankings become AI mentions because LLMs ground answers in web search.
- **Tier 2 — Off-site citation outreach (booster):** earn mentions on the industry domains LLMs actually cite for your queries (cited ~86% of the time vs. ~16% for generic sites).
- **Tier 3 — On-site tactics (optional, low-impact):** llms.txt, question headings, schema-for-AI — deprioritized, because testing shows they don't create visibility on their own.

It also builds a **GEO Topic Map** — the full universe of conversations where an LLM could recommend you (categories, competitors, use cases, personas, capabilities, pain points) — and demands **sales-depth, interview-sourced content + case studies**, warning against generic "Mirage Content."

**Inputs.** Your business profile + the pain-point inventory + keyword plan (reused as the topic-map raw material).

**Output.** A prioritized GEO plan: reality check, the topic map (sorted by Business Potential), Tier 1 owned pages to create/upgrade (routable to `content-brief`), Tier 2 outreach targets, optional Tier 3 notes, an honest measurement plan, and a sequencing recommendation. Topic map saved to `~/.pinpoint/geo/<domain>-topic-map.json`.

**Next:** `content-brief` (execute Tier 1), `geo-visibility` (measure).

---

### 6. geo-visibility

**Invoke:** `/pinpoint:geo-visibility` · *"check my AI visibility", "am I showing up in ChatGPT/Perplexity", "GEO scorecard", "share of voice in AI answers"*

**What it does.** Spot-checks and tracks whether AI engines actually **mention, cite, and recommend** you for your BOFU topics — the measurement half of GEO. Because no public API cleanly returns "what ChatGPT said," it uses three methods by fidelity and combines whatever's available:

| Method | Fidelity | Needs |
|---|---|---|
| **Paste-in** — you run the prompt, paste the answer | Highest (the real answer) | nothing |
| **Perplexity API** — real grounded answer + citations | High | `PERPLEXITY_API_KEY` |
| **Web-search grounding proxy** — what an LLM would *see* when grounding | Proxy (citation probability) | nothing (always on) |

Detection (mention/citation/competitor) is **deterministic**; whether you were genuinely *recommended* is the agent's read of a real answer, never regex-guessed, never set for the web proxy.

**Output.** A topic-level scorecard (0–100 visibility, cited?, prominence rank, share-of-voice vs competitors) with program rollups, **snapshotted and diffed against your last check** so you see movement. Snapshots in `~/.pinpoint/geo/visibility/<domain>/`.

```
AI VISIBILITY SCORECARD
Overall visibility : 88.0/100     Prior overall : 34.0 ▲
Coverage (present) : 100.0%       Cited : 66.7%     Avg SOV : 30.5%

Topic                                        Score  Cited  Rank  SOV%
best employee scheduling software for rest…  100.0    yes     1  33.3
how to stop double booking staff             100.0    yes     1  33.3
When I Work alternatives                      64.0   seen     2  25.0

MOVEMENT SINCE LAST CHECK
  +53.0  best employee scheduling software for restaurants  (47→100)
 +100.0  how to stop double booking staff  (0→100)
```

> For continuous, at-scale multi-engine tracking, a dedicated tool (Traqer.ai, Profound) is the right choice — Pinpoint gives you an honest, repeatable spot-check with no subscription. Zero-visibility topics route back to Tier 1 owned-content work.

**Next:** `geo-strategy` / `content-brief` to fix gaps.

---

### 7. conversion-tracking

**Invoke:** `/pinpoint:conversion-tracking` · *"which pages convert", "is my SEO driving leads", "conversion report", "traffic but no conversions"*

**What it does.** Measures pain-point SEO the way it's meant to be measured — in **leads and signups, not sessions.** Joins Google Search Console (clicks, impressions, position, queries) to GA4 key events (demos, trials, signups, quote requests, calls) at the landing-page level, so each page is scored by the conversions it drives.

**Inputs.** Requires **GA4 + GSC connected** (conversions are the point — it won't estimate them). Uses your business profile's `primary_conversion` event and `brand_terms` (to separate branded from non-branded).

**Output.** A per-page scorecard sorted by conversions (not clicks), each page classified:

- **Winner** → double down (expand the cluster, add internal links)
- **Ranking, not converting** → fix (intent mismatch / weak positioning / buried CTA) via `content-brief`
- **Not ranking yet** → wait/improve
- **Dud** → retire or repurpose

Plus a program-level summary (non-branded organic conversions this period vs. last) and what to build next. Optional snapshot to `~/.pinpoint/reports/<domain>-<date>.json`.

**Next:** back to `bofu-keyword-mapping` to expand what converts.

---

## The methods behind it

Two shared references define the strategy every skill obeys. Read them to understand *why* Pinpoint recommends what it does:

- **[shared/pain-point-method.md](shared/pain-point-method.md)** — the core: intent over volume, the six BOFU categories, "bleeding-neck" problems, Business Potential (BP 1–3) scoring, and measurement-by-conversion.
- **[shared/geo-method.md](shared/geo-method.md)** — the GEO Priorities Pyramid, grounding, the GEO Topic Map, "Mirage Content," citation outreach, and honest topic-level measurement. Faithful to Grow & Convert's Prioritized/Topic-Based GEO.
- **[shared/writing-principles.md](shared/writing-principles.md)** — the content-writing craft: the 5-step process, SERP analysis, the Detail Principle, Originality Nuggets, product-weaving, CTAs, on-page + meta, and the anti-Mirage bar.

Both enforce the same guardrails: **never fabricate** stats, quotes, reviews, or citations; **the product goes in the content**; **conversions are the scorecard**, clicks are diagnostics.

---

## Where Pinpoint stores things

All local state lives under `~/.pinpoint/` (gitignored, never committed):

```
~/.pinpoint/
├── .env                                  # PERPLEXITY_API_KEY, PAGESPEED_API_KEY
├── business-context/<domain>.json        # cached business/ICP/competitor/conversion profile
├── pain-points/<domain>.json             # pain-point inventory  (pain-point-discovery)
├── keyword-plans/<domain>.json           # ranked BOFU keyword clusters  (bofu-keyword-mapping)
├── geo/
│   ├── <domain>-topic-map.json           # GEO Topic Map  (geo-strategy)
│   └── visibility/<domain>/*.json        # AI-visibility snapshots  (geo-visibility)
└── reports/<domain>-<date>.json          # conversion snapshots  (conversion-tracking)
```

This cache is what lets the agent skip repeat questions and trend results over time. Delete a file to force a fresh run; say *"refresh business context"* to rebuild the profile.

---

## Configuration

Pinpoint reads API keys from, in order: `.env`, `.env.local`, then `~/.pinpoint/.env`. Example:

```bash
# ~/.pinpoint/.env
PERPLEXITY_API_KEY=pplx-...      # enables the Perplexity method in geo-visibility
PAGESPEED_API_KEY=AIza...        # optional: higher PageSpeed quota
```

Google Search Console / GA4 use local `gcloud` application-default credentials — the skills walk you through `gcloud` login and API enablement on first run. Never commit credentials; `~/.pinpoint/` and the usual credential files are already in [`.gitignore`](.gitignore).

---

## Command-line scripts

The skills call these for you, but you can run them directly. They live in [`scripts/`](scripts/):

| Script | Purpose |
|--------|---------|
| `preflight.py` | Verify gcloud + Search Console API; guided first-time setup |
| `list_gsc_sites.py` | List your Search Console properties |
| `analyze_gsc.py` | Pull and analyze Search Console performance |
| `show_gsc.py` | Quick GSC performance summary |
| `url_inspection.py` | Google URL Inspection API (index status) |
| `pagespeed.py` | PageSpeed Insights / Core Web Vitals |
| `geo_visibility.py` | Score AI-answer-engine visibility from observations (deterministic) |
| `geo_perplexity.py` | Optional: query the Perplexity Sonar API for grounded answers + citations |

Example — score a set of AI-visibility observations:

```bash
python3 scripts/geo_visibility.py --input observations.json --label weekly
# schema: skills/geo-visibility/references/observation-schema.md
```

---

## FAQ & honesty notes

**Do I need any API keys or paid tools to start?** No. Every skill runs on your input plus web research and labels anything estimated. Connect GSC/GA4/Ahrefs/Perplexity to make it quantitative.

**Can Pinpoint really see what ChatGPT/Gemini said?** Not directly — no public API returns that. `geo-visibility` is explicit: it uses a web-search *grounding proxy* (citation probability), the Perplexity API (a real grounded answer, if you add a key), and paste-in of answers you run (highest fidelity). It never fabricates an engine's answer, and it tells you which method measured each topic.

**Does it write AI-generated fluff?** No. The method explicitly warns against "Mirage Content" and requires sales-depth, interview-sourced specifics. Every unverified claim is flagged `[VERIFY]` — nothing is invented, for SEO or GEO.

**Why does it keep talking about conversions instead of traffic?** That's the whole point. A 200-visit page with 12 demo requests beats a 20,000-visit page with zero. Pinpoint surfaces both honestly and judges pages by leads.

**Will it push to my Git remote or change my site?** No. Pinpoint produces plans, briefs, drafts, and reports. Publishing and shipping are yours.

---

## Credit & license

The pain-point SEO and GEO methodology was developed and popularized by **[Grow & Convert](https://www.growandconvert.com/)**. Pinpoint is an independent, open-source implementation of that approach for AI agents; it is **not affiliated with or endorsed by** Grow & Convert, and does not bundle their tracking tool (Traqer.ai).

MIT licensed — see [LICENSE](LICENSE). Contributions welcome; see [CLAUDE.md](CLAUDE.md) for the engineering standard and [AGENTS.md](AGENTS.md) for how skills are registered.
