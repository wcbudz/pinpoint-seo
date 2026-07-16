# Voice-of-Customer Source Playbook

Concrete recipes for mining each VoC source in `pain-point-discovery`. The goal of every recipe is the same: extract **verbatim pain statements** — the exact words a real person used to describe a problem, workaround, desired outcome, or buying criterion — not paraphrased marketing language.

For every extracted statement, capture: the **verbatim phrase**, the **source** (class + specific location), and any **urgency/emotion markers** ("keeps breaking", "wasted a day", "finally", "switching from").

---

## 1. Manual paste / file drop (highest fidelity — always ask first)

**Sales-call transcripts / notes.** Mine for: the stated reason they took the call, objections ("we tried X but…"), the outcome they said they wanted, and the language they used for the problem. The moment a prospect describes *why now* is a bleeding-neck signal.

**Support tickets.** Mine for: recurring complaints, feature requests phrased as pain ("I can't…"), and the words used to describe what broke. High-frequency tickets = high-frequency pain.

**Review exports (G2, Capterra, Trustpilot, app stores).** Mine both your reviews and competitors'. The "Cons" and "What problem are you solving" fields are gold. Competitor 1–3★ reviews reveal the switching pains that feed alternatives keywords.

**Survey / NPS free-text.** Mine the open-ended answers, especially "what almost stopped you from buying" and "what would you change."

**Win/loss notes.** Why deals closed (the decisive pain) and why they didn't (the objection or missing capability).

Extraction prompt to run over pasted text:
> Pull every phrase where the person expresses a problem, frustration, workaround, desired outcome, or decision criterion. Quote verbatim. Note urgency/emotion words. Ignore neutral/positive filler.

---

## 2. Public web mining (best-effort, abundant — use WebSearch/fetch)

Run a spread of queries, fetch the top threads, extract pain statements and the way people phrase the solution they want. Useful query patterns (swap in the category/competitor):

- `site:reddit.com [category] problem` · `site:reddit.com [category] recommendation`
- `[competitor] alternative reddit` · `[competitor] vs` · `[competitor] "switched from"`
- `[category] "I hate"` · `[category] "frustrated with"` · `[category] "I wish"`
- `"looking for" [category] recommendation` · `best [category] for [ICP segment]`
- `[job to be done] how to` · `[category] "waste of time"`
- Review aggregators: `[competitor] reviews cons` · `[category] G2 reviews`

Prioritize threads with engagement (many replies/upvotes) — that's corroborated pain. **Never fabricate** a quote or review; if a thread is thin, mark the derived pain lower-confidence.

---

## 3. Connected MCP tools (high fidelity where authorized)

Only if the user has connected them (check via ToolSearch). Mine the same way as manual sources, at scale:

- **Intercom** — conversation search for complaint/《can't》/《how do I》 language.
- **HubSpot** — call notes, ticket subjects, deal-stage notes.
- **Slack** — internal #support / #sales channels where the team relays customer language.
- **Notion** — customer-research docs, user-interview notes.

Never assume a tool is connected; if it isn't, skip it and say so.

---

## 4. Keyword-tool corroboration (Ahrefs — confirm, don't discover)

Use Ahrefs to *validate* a discovered pain has real search demand and to capture the exact query phrasing:

- "Questions" and "matching terms" for the category and each competitor.
- Which pains already have ranking pages (validated demand) vs. gaps (opportunity).

Ahrefs tells you demand and phrasing; it does not tell you the pain. Never let it be the primary source of topics.

---

## Clustering & scoring (feeds the inventory)

Group raw statements into distinct pain points, then score each (see the SKILL for the full rubric):

- **Bleeding-neck (1–5)** — urgency/pain/cost of inaction. Emotional language + "shopping now" push it up.
- **Frequency (1–5)** — how often it recurs across sources (corroborate with Ahrefs volume as a tiebreaker).
- **Business Potential (1–3)** — is the product the direct answer (3), relevant (2), or tangential (1)?

Rank **BP → bleeding-neck → frequency**, and tag each pain with its likely BOFU keyword category. Save to `~/.pinpoint/pain-points/<domain>.json`.
