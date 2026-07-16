# Pinpoint — Skill Resolver for AI Agents

**This file is the universal entry point.** Any AI coding agent (Claude Code, Codex, Hermes, Cursor, etc.) reads this to know which Pinpoint skill to run for which user intent.

Pinpoint is a **pain-point SEO + GEO** toolkit. It finds the searches your buyers make when they're ready to solve a problem you solve, and measures the work in leads — not traffic. If a user mentions pain-point SEO, voice-of-customer research, BOFU keywords, comparison/alternatives content, or measuring SEO by conversions, route to the named skill below.

---

## How to use this file

1. **Match the user's intent** against the rows below.
2. **Read `shared/pain-point-method.md`** — the strategic method every skill depends on.
3. **Read the named skill's `SKILL.md`** and follow its procedure exactly.

All skills are **host-agnostic** — they work the same on every supported agent host.

---

## The pain-point SEO + GEO loop

The skills form a loop. Run them in order for a new program; jump in anywhere for a one-off. `geo-strategy` layers AI-answer-engine visibility on top of the same BOFU foundation.

| Intent | Skill | Path |
|---|---|---|
| Find customer pain points from reviews/tickets/calls/communities; voice-of-customer research; "what do my buyers search"; kick off a pain-point program | `pain-point-discovery` | `skills/pain-point-discovery/SKILL.md` |
| Turn pain points into prioritized BOFU keywords (category, comparison, alternatives, best-of, use-case); rank by intent not volume | `bofu-keyword-mapping` | `skills/bofu-keyword-mapping/SKILL.md` |
| Plan a conversion-first content brief (comparison / alternatives / best-of / category / use-case page); GEO-ready outline | `content-brief` | `skills/content-brief/SKILL.md` |
| Write or improve the full article; "write a blog post", "draft content", "rewrite this page to convert", SEO content writing, SERP-driven drafting | `content-writer` | `skills/content-writer/SKILL.md` |
| Build a prioritized GEO plan; "get cited by AI", "rank in ChatGPT/Perplexity/AI Overviews", GEO topic map, citation outreach, AI SEO strategy | `geo-strategy` | `skills/geo-strategy/SKILL.md` |
| Check/track AI-answer-engine visibility; "am I showing up in ChatGPT/Perplexity", AI citation tracking, GEO scorecard, share of voice in AI answers | `geo-visibility` | `skills/geo-visibility/SKILL.md` |
| Measure pages by leads/signups (GSC + GA4); "which pages convert"; "is my SEO driving revenue"; traffic-but-no-conversions | `conversion-tracking` | `skills/conversion-tracking/SKILL.md` |

---

## Shared context (read before running any skill)

- `shared/pain-point-method.md` — the strategy: pain-point SEO, the six BOFU keyword categories, Business Potential scoring, and measurement-by-conversion. **The heart of the toolkit.**
- `shared/geo-method.md` — the GEO strategy: the GEO Priorities Pyramid, the GEO Topic Map, grounding, "Mirage Content", citation outreach, and honest topic-level measurement. Read before any GEO work.
- `shared/writing-principles.md` — the content-writing craft: the 5-step process, SERP analysis, the Detail Principle, Originality Nuggets, product-weaving, CTAs, on-page + meta, and anti-Mirage. Read before writing any article.
- `shared/preamble.md` — script discovery + Google Search Console / GA4 auth.
- `shared/business-context.md` — the cached business/ICP/competitor/conversion profile every skill reuses.

---

## External dependencies

- **Google Search Console** — for live search performance (optional for discovery/briefing; required for conversion-tracking's ranking data).
- **Google Analytics 4** — required for `conversion-tracking` (the conversion numbers).
- **Ahrefs** (optional) — corroborate keyword demand/difficulty in `bofu-keyword-mapping`.
- **Intercom / HubSpot / Slack / Notion** (optional) — connected VoC sources for `pain-point-discovery`.

Skills check for missing credentials and walk the user through setup. Never invent credentials or silently skip a data source — surface the gap.

---

## Conventions for installers (managed-block fences)

Any installer that writes into a file the user also edits (their workspace `AGENTS.md`, `CLAUDE.md`, or host config) MUST wrap inserted content in a fence:

```
<!-- pinpoint:managed -->
... auto-generated rows ...
<!-- /pinpoint:managed -->
```

Re-running the installer rewrites only inside the fence. Anything outside is preserved.

---

## Bookkeeping

When a skill is added or removed, update:

1. The table above in this file.
2. `.claude-plugin/plugin.json` → `skills` array.
3. `VERSION`, `.claude-plugin/plugin.json`, and `.claude-plugin/marketplace.json` (version bump).
4. `CHANGELOG.md` (user-facing note).

A skill missing from this file or `plugin.json` is invisible to agents.
