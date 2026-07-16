# Changelog

All notable changes to Pinpoint are documented here. Versioning is semantic-ish: patch for skill fixes/additions, minor for meaningful capability jumps, major for breaking skill API changes. Keep `VERSION`, `.claude-plugin/plugin.json`, and `.claude-plugin/marketplace.json` in lockstep.

## Unreleased (tooling — no plugin version change)

Dev-only test harness; does not change any skill behavior, so the plugin version is unchanged.

- **Unit tests** (`test/unit/`, deterministic, no key) — real pytest coverage for `scripts/geo_visibility.py` (mention/citation detection, prominence rank, scoring, share-of-voice, snapshot diffing) and `scripts/geo_perplexity.py` (citation parsing, key loading, no-key exit-2 fallback). 20 tests, run on every commit.
- **Tier A eval runner** (`test/test_skill_quality.py`) — LLM-as-judge (Gemini Flash) that scores every `skills/*/SKILL.md` for clarity/completeness/actionability. Data-driven over all skills, gated behind `EVALS=1`, results written to `~/.pinpoint-evals/`. See `test/README.md`.
- Adds `requirements-test.txt`, `conftest.py`, `pytest.ini`. Tier B (E2E against `evals.json`) and Tier C (routing) are documented as not-yet-built.

## [0.4.3] — Google-quality writing layer

Adds the Google best-practices layer to `content-writer`, incorporating the non-conflicting parts of the established SEO content-writing reference alongside the existing Grow & Convert craft.

**New reference:**
- `content-writer/references/google-best-practices.md` — E-E-A-T (Experience/Expertise/Authoritativeness/Trustworthiness) with a YMYL + high-stakes/compliance gate, helpful-content signals and the Last-Click test, article structure, four title-hook patterns, an images section (informational-only, generation surfaces, image SEO), search-intent matching, landing/service/product/location page structures, structured data, an on-page checklist, and content/AI anti-patterns.

**Reconciled the two genuine tensions** so nothing conflicts with the craft:
- Depth over word count (never pad; ~1,000 words is a typical consequence of covering BOFU subtopics at sales depth, not a target).
- FAQ only when it answers real objections/PAA — not a forced block for "AI optimization."
- Images must be informational, never decorative (both sources already agree).

**Wiring:** `content-writer` now covers images (produced during the writing pass, not a TODO), hook-driven titles, structured data, and E-E-A-T/compliance in its draft + on-page steps; the self-edit checklist and the primary eval gained matching checks. No NotFair branding carried over.

## [0.4.2] — Reference libraries + eval fixtures

Rounds out every skill with supporting references and test fixtures. No behavior change to the playbooks; this makes them more usable and testable.

**New references (one per previously-thin skill):**
- `pain-point-discovery/references/voc-source-playbook.md` — per-source mining recipes, search-query patterns, and extraction prompts for all four VoC sources.
- `bofu-keyword-mapping/references/keyword-category-recipes.md` — expansion recipes and modifiers for the six categories, with a prioritization worked example showing the volume-vs-BP inversion.
- `geo-strategy/references/citation-outreach-playbook.md` — finding cited domains, qualifying targets, outreach angles, and draft-don't-send pitching.
- `conversion-tracking/references/query-recipes.md` — the exact GSC + GA4 query shapes for the page-level conversion join.
- `geo-visibility/references/example-observations.json` — a ready, runnable example input for `geo_visibility.py` (verified against the engine).

**Eval fixtures — `evals/evals.json` for all seven skills** (3 evals each, 21 total). Each eval's expectations test the method's distinctive behaviors: BP-over-volume ranking, no fabrication, product-in-content, honest tooling limits, and pushback on low-BP topics. Matches the standard `{skill_name, evals:[{id, prompt, expected_output, files, expectations[]}]}` schema.

Every reference is linked from its SKILL.md.

## [0.4.1] — Deeper writing craft

Enriches `content-writer` and `shared/writing-principles.md` with two more Grow & Convert methods:

- **Writing the introduction (the Specificity Strategy)** — a four-step intro method (name the reader → know how they arrived → find the specific/original angle → open on it) plus the psychology of why generic, high-school-paper intros destroy trust and conversion.
- **Applying the Detail Principle** — the mechanics of depth: a supporting detail behind every claim (why/how/example/data), specific pain-point scenarios over stats, layered/pyramidal detail, cutting filler sentences, "advanced is a topic choice not a writing choice," and "if you can't supply the detail you don't understand the claim."

The `content-writer` draft step and self-edit checklist now enforce an intro test and a filler test. No new skill; refinement of the existing writer.

## [0.4.0] — Content writer

Adds a dedicated article-writing skill, faithful to Grow & Convert's SEO content-writing method — turning briefs and keywords into finished articles that rank *and* convert.

**New skill:**
- `content-writer` — writes or improves full articles via the 5-step method: business-value keyword → **SERP analysis** (the #1 step: ranking post type, required subtopics, gaps, true intent) → post type/angle/structure → original **non-beginner** draft (pain-point lead, product woven in as demonstration, the **Detail Principle**, **Originality Nuggets**, honest positioning, real CTA) → on-page keyword coverage (no stuffing) + click-pitch meta. Runs a self-edit "Mirage test" before delivering; handles both new content and improving existing pages (e.g. "ranking, not converting" pages from `conversion-tracking`). Never ships generic Mirage Content; never fabricates evidence (`[VERIFY]` flags).

**New shared reference:**
- `shared/writing-principles.md` — the full content-writing craft, attributed to Grow & Convert. Read before writing any article.

**Wiring:** `content-brief`'s optional-draft step now delegates to `content-writer` (no duplicated logic); registered in `AGENTS.md` + `plugin.json`; VERSION/manifests bumped to 0.4.0; README + changelog updated. Seven skills total.

## [0.3.0] — AI-visibility checker

Adds GEO *measurement* — an honest, repeatable check of whether AI answer engines actually cite and recommend the brand, trended over time.

**New skill:**
- `geo-visibility` — scores topic-level AI visibility and share-of-voice vs competitors across ChatGPT, Perplexity, Gemini, and Google AI Overviews. Uses a tiered set of methods by fidelity: a live **web-search grounding proxy** (always available, since LLMs ground answers in web search), the **Perplexity API** (if a key is set), and **paste-in** of real answers the user runs. Snapshots each run and diffs against the previous one to show movement. Explicit about tooling limits (continuous multi-engine tracking still wants a dedicated tool like Traqer.ai/Profound) and never fabricates an engine's answer.

**New scripts:**
- `scripts/geo_visibility.py` — deterministic scoring engine: brand-mention and citation detection, competitor share-of-voice, prominence rank, per-topic and program-level scoring, snapshot + diff. Detection is deterministic; only recommendation sentiment is the agent's labeled judgment of a real answer.
- `scripts/geo_perplexity.py` — optional helper that queries the Perplexity Sonar API and emits observations. Requires `PERPLEXITY_API_KEY`; exits cleanly (code 2) with a fallback message when absent — never guesses an answer.

**Wiring:** `geo-strategy`'s measurement step now delegates to `geo-visibility`; registered in `AGENTS.md` + `plugin.json`; VERSION/manifests bumped to 0.3.0; README + changelog updated.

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
