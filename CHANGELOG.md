# Changelog

All notable changes to Pinpoint are documented here. Versioning is semantic-ish: patch for skill fixes/additions, minor for meaningful capability jumps, major for breaking skill API changes. Keep `VERSION`, `.claude-plugin/plugin.json`, and `.claude-plugin/marketplace.json` in lockstep.

## [0.2.0] — GEO strategy

Adds a dedicated Generative Engine Optimization layer, faithful to the Grow & Convert GEO method (Prioritized GEO + Topic-Based GEO).

**New skill:**
- `geo-strategy` — builds a prioritized GEO plan: the **GEO Priorities Pyramid** (Tier 1 owned content that ranks → Tier 2 off-site citation outreach → Tier 3 optional on-site tactics) and a **GEO Topic Map** across every product angle (categories, competitors, use cases, personas, capabilities, pain points). Explains "grounding" (AI visibility follows BOFU rankings — ~77–82% correlation), warns against "Mirage Content", plans citation outreach to the domains LLMs actually cite, and sets up honest topic-level measurement.

**New shared reference:**
- `shared/geo-method.md` — the full GEO framework, attributed to Grow & Convert. Read before any GEO work.

**Refined:**
- `content-brief` GEO checklist (`references/geo-checklist.md`) — realigned to the pyramid. On-site formatting tactics (llms.txt, question headings, forced FAQs, schema-for-AI) are now correctly labeled optional and low-impact; the real levers — BOFU ranking, sales-depth specificity, differentiation, and case studies — are elevated. Corrects a v0.1 over-emphasis on on-page hacks.
- `shared/pain-point-method.md` — GEO section reconciled to point at `geo-method.md` and state the grounding/pyramid truth.

## [0.1.0] — Initial release

First public release. A host-agnostic pain-point SEO + GEO plugin implementing the Grow & Convert method for AI coding agents.

**Skills (the pain-point loop):**
- `pain-point-discovery` — mine voice-of-customer signal (manual paste/file drop, public web mining, connected MCP tools, Ahrefs corroboration) into a ranked pain-point inventory scored by urgency, frequency, and business potential.
- `bofu-keyword-mapping` — expand pain points into bottom-of-funnel keywords across the six categories (category, comparison, alternatives, best-of, use-case, product-specific), ranked by Business Potential over volume.
- `content-brief` — conversion-first briefs/drafts for the five pain-point page archetypes, structured for both classic search and GEO citation.
- `conversion-tracking` — join Google Search Console to GA4 at the page level and score each page by the leads it drives.

**Shared:**
- `shared/pain-point-method.md` — the strategic core: intent-over-volume, VoC-driven topics, product-in-content, conversion measurement, and GEO.
- `shared/preamble.md` — script discovery + GSC/GA4 auth.
- `shared/business-context.md` — cached business/ICP/competitor/conversion profile reused across skills.

**Plumbing:**
- Python scripts for Google Search Console, GA4, and PageSpeed (local gcloud auth), adapted from the MIT-licensed Toprank/NotFair project.
