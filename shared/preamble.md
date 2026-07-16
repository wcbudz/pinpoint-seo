# Pinpoint Shared Preamble

Every Pinpoint skill reads this before doing anything else. It handles script discovery, Google Search Console / GA4 authentication, and property selection in one place — so individual skills don't repeat the logic.

Live data is **optional**. Pain-point discovery and BOFU mapping can run entirely on voice-of-customer input and web research. GSC/GA4 make prioritization and measurement quantitative. If the user has no analytics connected, skills still work — they just mark volume/conversion figures as estimates and say so.

## Step 1 — Check for a cached session

If gcloud credentials already exist and the user has selected a GSC property in this session, skip to Step 4. Signs of a cached session:
- `gcloud auth application-default print-access-token` succeeds silently
- The target URL is already known from the conversation

## Step 2 — Locate skill scripts

All Pinpoint skills share the Python scripts in the repo's `scripts/` directory. Locate them once:

```bash
SKILL_SCRIPTS=$(find ~/.claude/plugins ~/.claude/skills ~/.codex/skills .agents/skills . -type d -name scripts -path "*pinpoint*" 2>/dev/null | head -1)
[ -z "$SKILL_SCRIPTS" ] && SKILL_SCRIPTS=$(find . -type d -name scripts -path "*pinpoint*" 2>/dev/null | head -1)
[ -z "$SKILL_SCRIPTS" ] && echo "ERROR: pinpoint scripts not found" && exit 1
```

Use `$SKILL_SCRIPTS` for all subsequent script calls.

## Step 3 — Preflight (only if the skill needs live data)

Skills that read GSC/GA4 (`conversion-tracking`, and the quantitative paths of `bofu-keyword-mapping`) run the preflight to ensure gcloud is installed, a GCP project exists, and the Search Console API is enabled:

```bash
python3 "$SKILL_SCRIPTS/preflight.py"
```

- **`OK: All dependencies ready.`** — continue to Step 4.
- **Browser opens for Google login** — user logs in with the Google account that owns their Search Console / GA4 properties. Preflight finishes automatically after login.
- **`gcloud init` runs** — first-time user; the wizard walks them through setup, then preflight continues.
- **`Search Console API: enabled`** — preflight auto-enabled the API. No action needed.
- **ERROR enabling the API** — user enables manually: `gcloud services enable searchconsole.googleapis.com`.
- **gcloud not found** — OS-specific install instructions print. Install, then re-run.
- **User wants to skip analytics** — fine. Live volume/conversion data won't be available; skills operate on VoC + web research and label figures as estimates.

Skills that only do discovery/briefing (`pain-point-discovery`, `content-brief`) can skip Step 3 entirely unless the user asks to corroborate with GSC data.

## Step 4 — Proceed

Scripts are at `$SKILL_SCRIPTS`, auth is ready (or intentionally skipped). Hand control back to the invoking skill. Do not re-run the find command.

## Optional API keys

Some scripts use a PageSpeed key and other providers. Skills read them from, in order: `.env`, `.env.local`, then `~/.pinpoint/.env`. Never commit these; `.pinpoint/` is gitignored.
