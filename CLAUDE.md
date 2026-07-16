# Pinpoint — Pain-Point SEO + GEO Plugin (Claude Code, Codex, Hermes)

**This is a public, open-source plugin that ships to users.** Every change here is user-facing.

Pinpoint is a host-agnostic plugin providing **pain-point SEO + GEO** skills for AI coding agents. It implements the pain-point SEO method (popularized by Grow & Convert): find the bottom-of-funnel searches a buyer makes when they're ready to solve a problem you solve, mined from real customer language, and measure the work in leads — not traffic. Distributed via the `wcbudz` Claude Code marketplace and via direct agent install on Codex and Hermes.

## Engineering Execution Standard

**Surgical, verified, minimum-change engineering.** Make the smallest scoped change that solves the real problem, verify it, and don't disturb anything else.

- **Understand before changing.** Inspect the relevant skill, shared context, and failure mode before editing.
- **State material assumptions.** If ambiguity changes behavior or user-visible output, clarify before acting.
- **Prefer the smallest correct change.** No speculative features, premature abstractions, or unrelated refactors.
- **Match existing style.** Clean up only mess your change introduces. Mention unrelated issues; don't silently fix them.
- **Make success verifiable.** For a skill, define the expected output and walk it end-to-end before shipping.
- **Leave the system easier to operate.** If a workflow recurs, encode it as a skill, reference, or guardrail.

## The method is the product

Pinpoint's value is not "more SEO skills." It's a specific, opinionated method. Every skill must stay true to `shared/pain-point-method.md`:

- **Purchase intent over search volume.** Never let a high-volume, low-intent keyword outrank a low-volume, high-intent one. That inversion is the exact mistake the method exists to fix.
- **Topics come from customers, not keyword tools.** Pain points are discovered from real voice-of-customer sources and only *corroborated* with keyword data.
- **The product goes in the content.** This is not keep-the-product-out SEO. Position it honestly and prominently.
- **Measure in conversions.** Leads and signups are the scorecard; clicks, impressions, and position are diagnostics.
- **Never fabricate.** No invented stats, quotes, reviews, or citations — for SEO or GEO. If VoC is thin, say so and mark topics as hypotheses.

If a request violates the method, push back with reasoning before implementing it.

## Working style: brutal honesty, relentless quality

This ships to real users. Hold the line:

- **Be brutally honest.** If a request is a bad idea, say so with reasoning. "This won't convert because X" beats a polite page that fails.
- **Challenge the premise.** Is this the right pain point? Does the product honestly fit (BP ≥ 2)? Will it drive leads, or just traffic?
- **Relentless about quality.** No half-finished skills, no untested prompts, no fabricated data. If it's not ready for a customer's environment, it's not ready to commit.
- **Surface tradeoffs explicitly.** Name hidden costs (prompt fragility, maintenance, user confusion) before writing.

## Repository structure

- `skills/` — the four host-agnostic skills, each a folder with `SKILL.md` (+ `references/`).
- `shared/` — `pain-point-method.md` (strategy), `preamble.md` (auth/setup), `business-context.md` (cached profile).
- `scripts/` — Python plumbing for Google Search Console / GA4 / PageSpeed (local `gcloud` auth).
- `.claude-plugin/` — `plugin.json` + `marketplace.json` (Claude Code registration).
- `AGENTS.md` — the universal skill resolver every non-Claude host reads.

## When adding or modifying a skill

1. Create/edit the skill under `skills/<name>/` with a `SKILL.md` containing valid frontmatter (`name`, `description` with trigger phrases).
2. **Register it in `AGENTS.md`** under the intent table — a skill not listed there is invisible to Codex/Hermes.
3. **Register it in `.claude-plugin/plugin.json`** under `skills` — a skill on disk but not listed there won't appear in the installed Claude Code plugin.
4. Bump the version in three places: `VERSION`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`.
5. Update `CHANGELOG.md` with a user-facing note.
6. Verify the skill end-to-end before shipping.

## Critical: this ships to users

- Treat every commit as a release candidate. Broken skills or bad prompts become bug reports.
- Never add secrets, credentials, or private data. This repo is public. Local state lives in `~/.pinpoint/` (gitignored), never in the repo.
- `SKILL.md` frontmatter (`name`, `description`, triggers) is how the agent decides to invoke a skill — typos or stale descriptions break discovery.

## Branding: Pinpoint

The product is **Pinpoint**. User-facing text, docs, and namespaces use Pinpoint / `.pinpoint/` / `mcp__pinpoint__*` / `pinpoint:managed`. Credit the pain-point SEO method to Grow & Convert where relevant; do not claim their brand as ours.
