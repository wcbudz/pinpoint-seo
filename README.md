# Pinpoint

**Pain-point SEO + GEO for AI coding agents.** Find the searches your buyers make when they're ready to solve a problem you solve — and win them.

Pinpoint is a host-agnostic plugin (Claude Code, Codex, Hermes) that implements **pain-point SEO** — the method popularized by [Grow & Convert](https://www.growandconvert.com/). Instead of chasing high-volume, top-of-funnel traffic that never converts, Pinpoint mines your real customer language, targets the bottom-of-funnel searches a ready-to-buy prospect actually makes, and measures the work in **leads and signups — not sessions.**

> *"What problems are my customers actually searching for?"*
> *"Which keywords will bring buyers, not just traffic?"*
> *"Are my content pages driving demos — or just clicks?"*

Free, open-source, MIT-licensed.

---

## Why pain-point SEO

Most SEO chases keywords with big search volume. Those visitors read one article and leave. Pain-point SEO does the opposite:

- **Purchase intent over volume.** A keyword with 40 searches/month where every searcher is evaluating a purchase beats one with 20,000 searches where nobody is. Pinpoint ranks opportunities by intent and business fit first, volume last.
- **Topics from customers, not keyword tools.** The best topics come from how real buyers describe their problems — sales calls, support tickets, reviews, Reddit. Keyword tools only confirm the demand.
- **The product belongs in the content.** The reader is already problem-aware and comparing solutions. Pinpoint pages position your product honestly, inside the article.
- **Measured in conversions.** Leads and signups are the scorecard. Clicks and rankings are diagnostics.

This works for classic search **and GEO** (Generative Engine Optimization) — pain-point queries like "X vs Y", "best X for Y", and "alternatives to X" are exactly what ChatGPT, Perplexity, and Google AI Overviews answer for problem-aware buyers.

---

## The loop

Six skills that form a closed loop:

| # | Skill | What it does |
|---|-------|--------------|
| 1 | **pain-point-discovery** | Mines voice-of-customer signal — your transcripts/tickets/reviews, public web (Reddit, G2, forums), connected tools (Intercom, HubSpot), and Ahrefs — into a ranked inventory of problem-aware topics. |
| 2 | **bofu-keyword-mapping** | Turns pain points into prioritized bottom-of-funnel keywords across six categories (category, comparison, alternatives, best-of, use-case, product-specific), ranked by Business Potential. |
| 3 | **content-brief** | Produces conversion-first briefs (or drafts) for the page types that convert — comparison, alternatives, best-of, category, use-case — at sales-conversation depth. |
| 4 | **geo-strategy** | Builds a prioritized GEO plan to get recommended by ChatGPT, Perplexity, and AI Overviews — the GEO Priorities Pyramid (owned content → citation outreach → optional on-site) and a GEO Topic Map across every product angle. |
| 5 | **geo-visibility** | Tracks whether AI engines actually cite you: a web-search grounding proxy (always), the Perplexity API (if keyed), and paste-in of real answers → a topic-level visibility + share-of-voice scorecard, snapshotted to show movement over time. |
| 6 | **conversion-tracking** | Joins Google Search Console to GA4 at the page level, scoring each page by the leads it drives. Winners to double down on; traffic-with-no-conversions to fix. |

Run them in order for a new program, or jump in anywhere.

---

## See it work

```
You:    /pinpoint:pain-point-discovery

Pinpoint: Which voice-of-customer sources can I use?
          - Paste transcripts/tickets/reviews (best signal)
          - Public web mining (Reddit, G2, forums)
          - Connected tools (Intercom, HubSpot, Slack)
          - Ahrefs (corroborate demand)

You:    Here are 40 support tickets [pasted]. Also mine Reddit.

Pinpoint: Pain-Point Inventory for acme.com

          ┌───────────────────────────────────────┬────┬──────────────┬──────────┐
          │ Pain point                            │ BP │ Bleeding-neck│ Evidence │
          ├───────────────────────────────────────┼────┼──────────────┼──────────┤
          │ Scheduling takes hours, still conflicts│ 3 │ █████ 5      │ 11 (t/rd)│
          │ Can't see labor cost while scheduling  │ 3 │ ████  4      │ 7  (t)   │
          │ Staff miss shift-change notifications  │ 2 │ ███   3      │ 5  (rd)  │
          └───────────────────────────────────────┴────┴──────────────┴──────────┘

          Top play: the scheduling-conflict pain is BP-3 and bleeding-neck.
          Customers literally say "double-booked again." Attack it first.

          → Next: /pinpoint:bofu-keyword-mapping
```

---

## Install

**Claude Code:**

```
/plugin marketplace add wcbudz/pinpoint-seo
/plugin install pinpoint@wcbudz
```

**Codex / Hermes / other agents:** point the host at this repo — it reads `AGENTS.md` and routes intents to the skills. See [INSTALL_FOR_AGENTS.md](INSTALL_FOR_AGENTS.md).

---

## Connect your data

All integrations are optional; skills degrade gracefully and label estimates as estimates.

- **Google Search Console** — live search performance (required for conversion-tracking's ranking data).
- **Google Analytics 4** — the conversion numbers (required for conversion-tracking).
- **Ahrefs** — corroborate keyword demand/difficulty (optional).
- **Intercom / HubSpot / Slack / Notion** — connected voice-of-customer sources (optional).

Skills walk you through auth on first run. Local state (business profiles, pain-point inventories, keyword plans) is cached under `~/.pinpoint/` and never committed.

---

## Credit

The pain-point SEO methodology was developed and popularized by **[Grow & Convert](https://www.growandconvert.com/)**. Pinpoint is an independent, open-source implementation of that approach for AI agents; it is not affiliated with or endorsed by Grow & Convert.

## License

MIT. See [LICENSE](LICENSE).
