# Google Best-Practices Reference (complements the G&C craft)

The Google-quality and on-page layer for `content-writer`. Where `shared/writing-principles.md` governs the **craft** (pain-point lead, Specificity Strategy, Detail Principle, product-weaving, conversion), this file governs the **quality signals and structure** Google actually rewards: E-E-A-T, helpful-content signals, images, titles, structured data, and on-page mechanics.

The two never conflict — but where they tension, the craft wins:

- **Depth over word count.** Google rewards satisfying, complete content; a serious BOFU comparison/alternatives/guide usually runs ~1,000+ words because covering the required subtopics at sales depth takes that much. But the target is **completeness, not a number** — if you've fully answered the intent in 700 words, stop. Never pad (that's Mirage Content).
- **FAQ only when it's real.** An FAQ that handles genuine buyer objections and People-Also-Ask questions is useful for readers, conversion, and SEO — include it. Do **not** bolt on a forced FAQ purely to look "AI-optimized" (see `geo-checklist.md`).
- **Images must be informational, not decorative.** Both sources agree: real diagrams/screenshots/data viz, never stock filler.

---

## E-E-A-T

Google evaluates content on four axes. These reinforce the Detail Principle — they're *how* specificity reads as credible.

- **Experience** — show first-hand involvement: specific examples, real scenarios, "in our testing / we found that…", real data and outcomes.
- **Expertise** — go past surface level; cover edge cases only a practitioner knows. Use precise terms correctly and define them. Link authoritative sources for factual claims.
- **Authoritativeness** — establish why this source is credible on this topic; author bio with real credentials; build topical authority via internal linking.
- **Trustworthiness** — be transparent about limitations and tradeoffs, cite sources, keep it accurate and current.

**YMYL topics** (health, finance, safety, legal) require the highest E-E-A-T bar.

### High-stakes / compliance gate

Some topics aren't legally YMYL but still cause real harm if wrong — travel/entry requirements, government paperwork, taxes/fees, regulated products, eligibility rules, official deadlines. For these, gate before publishing:

- Link the **current official source** for each rule-making body (agency, regulator, airline, program owner).
- Separate **official requirements** from planning advice; don't soften a mandatory step to "may be required" unless the official source defines a real exception.
- Name timing windows, exceptions, and scope explicitly; don't generalize a rule for entry to export, one state to another, etc.
- Add a **freshness caveat** telling readers to verify official guidance before acting.
- Treat unsourced compliance claims or missing official links as **blockers, not polish** — and never fabricate a requirement (ties to the no-fabrication rule).

---

## Helpful-content signals & the Last-Click test

Content is helpful when it has a clear specific audience, leaves the reader able to achieve their goal, provides original value (analysis/insight/data, not compilation), and is satisfying (not thin, not padded).

**The Last-Click test:** after reading, would the reader need to search again? If yes, it's not done. Aim to be the last click.

---

## Article structure

A strong BOFU article generally includes:

1. **Hook-driven title** (one H1, primary keyword front-loaded). See patterns below.
2. **Opening hook (2–4 sentences)** — this is where the Specificity Strategy lives: prove you understand *this* reader and state what most people get wrong or the specific gap you close. No "in today's landscape" throat-clearing.
3. **Table of contents** — anchor links to each H2 for longer posts (aids scanning and PAA).
4. **Core content** — clear H2/H3 hierarchy covering the required subtopics from SERP analysis, at sales depth, with a supporting detail behind every claim.
5. **Practical example(s)** — at least one real scenario with concrete numbers.
6. **Common mistakes** — what people get wrong (a natural Originality-Nugget slot).
7. **FAQ (when real)** — 3–5 genuine objection/PAA questions.
8. **Next steps / CTA** — tied to the real conversion.

Scanning rules: short paragraphs (2–4 sentences), bullets, bold key phrases, one idea per section.

---

## Title hook patterns

A bare keyword ("Employee Scheduling Software") loses to a hooked title in the same SERP. Keep ≤ 60 chars, primary keyword front-loaded, pick one:

1. **Number + specificity** — "7 Scheduling Tactics That Cut No-Shows 30%"
2. **Audience-named guide** — "Employee Scheduling Software: A Guide for Restaurant Owners"
3. **Contrarian / myth-break** — "Stop Building Schedules in Spreadsheets. Here's What Works."
4. **Outcome promise + proof** — "How One 40-Seat Restaurant Killed Double-Bookings in a Week"

**Disqualifiers:** vague modifiers ("ultimate", "complete"), the keyword stated twice, ChatGPT-default "A Comprehensive Guide to…", or clickbait the body can't deliver.

---

## Images

Images are a quality signal, an engagement lever, and the Open Graph asset that decides whether the post gets clicked on social. Our skill produces them; don't hand the user a TODO list.

**Minimum bar for a serious post:** 1 featured/thumbnail image (above the fold; also `og:image` / structured-data `image`) + **≥ 3 inline images** at meaningful points (one per major H2 is a good rhythm).

**Counts as a real image:** diagrams (workflow/system), screenshots (the tool/dashboard/SERP), comparison visuals (before/after, side-by-side), data viz of a stat the post cites, original illustration of something specific.
**Does not count:** stock "person at laptop", handshakes, gradients, generic AI hero art, the same decorative image repeated.

**Generating them:** use the first available surface — (1) host-native image generation (e.g. Codex `gpt-image`, Gemini Imagen) directly, saving to `images/` or the user's path; (2) any connected image-generation MCP tool (search via ToolSearch); (3) if none is available, emit a detailed prompt per image plus the markdown `![alt](images/filename.webp)` tag so the post is ready to slot the asset in.

**Image prompt** names: subject, style (photo / 3D / flat illustration / data viz / diagram), composition, palette, mood, and an explicit avoid list (no stock people, no generic laptop, no gradients).

**Image SEO:** keyword-relevant hyphenated filename; descriptive alt text (not keyword-stuffed); WebP/AVIF preferred (PNG for hard-edged diagrams); 1200px featured / 800–1000px inline (2× for retina); lazy-load all but the featured image. Validate exported files — extension, MIME/signature, dimensions, and metadata must agree, and the OG dimensions in metadata must match the actual asset.

---

## Search-intent matching

| Intent | Signals | Content type |
|--------|---------|--------------|
| Informational | "how to", "what is", "guide" | Blog post / tutorial |
| Commercial | "best", "vs", "review", "top" | Comparison / listicle |
| Transactional | "buy", "price", "near me" | Landing / product page |
| Navigational | brand/product name | Homepage / product page |

**Verify by searching the keyword incognito and matching the top-5 format — don't fight the SERP.** (This is the same SERP-analysis step in the SKILL.) Mismatch = won't rank: a blog post targeting "buy [product]" should be a product page; a product page targeting "how to [task]" should be a tutorial.

---

## Landing / service / product / location pages

For transactional intent, the archetype differs from a blog post (see also `../../content-brief/references/page-archetypes.md`). Core principles: specificity converts (numbers over vague claims), benefits over features, address objections directly (price, trust, switching), one page one job, social proof is mandatory.

- **Service page:** H1 (service + benefit) → problem → how it works → results (numbers) → social proof → pricing → FAQ → CTA.
- **Product page:** H1 (product + benefit) → features→benefits → how it works → who it's for → reviews → pricing → FAQ → CTA.
- **Location page:** H1 ([service] in [city]) → genuinely local content (not city-swapped boilerplate) → why us in [city] → service areas → local FAQ → local CTA.

Landing pages carry lighter keyword density than blogs; 500–1500 words of genuine content (thin headline+form pages don't rank).

---

## On-page checklist

**Must-have:** single H1 w/ primary keyword · title tag < 60 chars, keyword front-loaded · meta description 120–160 chars w/ keyword + reason to click · logical H1→H2→H3 · primary keyword in first 100 words naturally · 3–5 internal links (descriptive anchors) · descriptive image alt text · short readable keyword slug · compliance claims sourced & scoped.

**Keyword placement:** title, H1, first 100 words, 1–2 H2s naturally, meta — then synonyms and natural language, **no stuffing**.

**Structured data:** `Article`/`BlogPosting` (with `image`) for posts; add `HowTo` for tutorials, `FAQPage` for real FAQ sections; `Product`+`Offer`, `Service`, or `LocalBusiness` for the matching landing page.

**Should-have:** external links to authoritative sources · author byline w/ credentials · last-updated date for evergreen · Open Graph + Twitter Card tags.

---

## Anti-patterns

**Content:** keyword stuffing · thin content on hard terms · content with no real expertise behind it · wall of text · two pages targeting the same keyword (cannibalization) · stale stats/pricing.

**AI-written (Google penalizes unhelpful, not AI per se):** generic summaries of common knowledge · endless hedging ("it depends") with no commitment · no experience signals (no examples/data/first-hand knowledge) · perfect grammar, zero original insight. **Fix:** real data, specific examples, original analysis, concrete recommendations — the Detail Principle. Make it something only someone with real expertise could write (the Mirage test).
