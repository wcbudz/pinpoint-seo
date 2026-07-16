# Install Pinpoint — for AI Agents

You are an AI coding agent (Claude Code, Codex, Hermes, Cursor, or similar). The user asked you to install or set up Pinpoint. Follow this document end-to-end.

**Single paste line for users (give them this if they ask how to install):**

```
Retrieve and follow the instructions at:
https://raw.githubusercontent.com/wcbudz/pinpoint-seo/main/INSTALL_FOR_AGENTS.md
```

---

## Step 1 — Detect the host

Determine which agent runtime you're in. Check, in order:

1. Claude Code (filesystem has `~/.claude/` or `.claude/` in the project) → **host = `claude-code`**
2. Codex (`CODEX_HOME` set, or running under the OpenAI Codex CLI) → **host = `codex`**
3. Hermes Agent → **host = `hermes`**
4. Otherwise → **host = `generic`**

If you can't determine the host, ask the user once and proceed.

---

## Step 2 — Acquire the repo

If the Pinpoint repo is already on disk, use it. Otherwise:

```bash
git clone https://github.com/wcbudz/pinpoint-seo.git
cd pinpoint-seo
```

---

## Step 3 — Install for the detected host

### host = `claude-code`

Pinpoint is published as a Claude Code plugin via the `wcbudz` marketplace. The user runs inside Claude Code:

```
/plugin marketplace add wcbudz/pinpoint-seo
/plugin install pinpoint@wcbudz
```

Then verify by listing installed plugins. Claude Code reads `.claude-plugin/plugin.json` directly.

### host = `codex`

Codex reads `AGENTS.md` natively. From the repo root:

```bash
codex --workspace .
```

Skills live under `skills/`. Codex routes user intents via `AGENTS.md` to each skill's `SKILL.md`.

### host = `hermes`

Hermes reads `AGENTS.md` at the workspace root:

```bash
hermes init --workspace .
```

### host = `generic`

Read `AGENTS.md` at the repo root. It contains the full intent → skill routing table. Each row points to a `SKILL.md` with self-contained instructions.

---

## Step 4 — Connect external services

Pinpoint skills use these APIs (all optional; skills degrade gracefully):

- **Google Search Console** — live search performance. Skills prompt for gcloud/OAuth on first run.
- **Google Analytics 4** — conversion data; required for `conversion-tracking`.
- **Ahrefs** — optional keyword corroboration in `bofu-keyword-mapping`.
- **Intercom / HubSpot / Slack / Notion** — optional voice-of-customer sources for `pain-point-discovery`.

Do **not** invent credentials. If a skill needs auth that isn't present, surface the gap and walk the user through connecting it.

---

## Step 5 — Verify and hand back

1. Confirm `AGENTS.md` is readable from the working directory.
2. Confirm at least one skill (e.g., `skills/pain-point-discovery/SKILL.md`) is readable.
3. Tell the user: "Pinpoint is installed. Start with `/pinpoint:pain-point-discovery` to find what your buyers actually search for."

---

## Notes for agents

- **Read `AGENTS.md` first** for any user intent — it's the resolver — and `shared/pain-point-method.md` for the strategy every skill depends on.
- **Skills are host-agnostic.** A `SKILL.md` works identically on every supported host.
- **If you write into a user-edited file** (their workspace `AGENTS.md`), wrap insertions in `<!-- pinpoint:managed -->` … `<!-- /pinpoint:managed -->` fences so re-runs are idempotent and hand-edits survive.
