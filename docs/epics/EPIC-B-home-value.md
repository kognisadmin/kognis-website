# EPIC B — Home / Value Communication

**Goal:** The home page expresses the *real value* of Kognis. A first-time visitor understands what the tool does, for whom, and why it matters — with zero marketing filler.

> **~~BLOCKER `[PRODUCT-INPUT]`~~ RESOLVED (2026-07-21):** Kognis is an AI SOC Analyst platform (triages/investigates/resolves alerts inside your SIEM+EDR, humans in control). Real copy landed for B1 & B2. B3 still needs a real proof artifact; numeric claims (ROI, time saved) deferred until pilot metrics are publishable.

**Banned vocabulary (whole site):** "revolutionary", "cutting-edge", "AI-powered synergy", "world-class", "unleash", "supercharge", "game-changing", superlatives without evidence.

---

## Story B1 — Hero section

**Status:** REVIEW | **Priority:** P1 | **Estimate:** M | **Depends on:** E2, [PRODUCT-INPUT]

As a first-time visitor, within 5 seconds I understand what Kognis does and who it is for, so I can decide whether to keep reading.

*Real copy landed (product input received). Home = `src/index.html`.*

### Acceptance Criteria
- [x] Headline "Your SOC, at machine speed." — 5 words, plain-language outcome
- [x] Supporting sentence names the user (SOC team) + context — 25 words (`.hero__lede`)
- [x] Primary CTA "Start in Shadow Mode" → `get-started.html`; secondary "See a Live Investigation" → `how-it-works.html`
- [x] No stock photography; hero is type + CTAs only
- [x] Hero built to fit the first viewport on 375 px above the CTA (compact padding; live check at review)
- [x] Real single `<h1>`; exactly one `<h1>` on the page (verified)

### Definition of Done
- Copy passes banned-vocabulary check (verified) ✅; renders on mobile and desktop *(pending human render)*

---

## Story B2 — Real value section

**Status:** REVIEW | **Priority:** P1 | **Estimate:** M | **Depends on:** E2, [PRODUCT-INPUT]

As an evaluating user, I see 3–4 concrete capabilities, each framed as a problem it solves with an observable outcome, so I can judge fit quickly.

*Real copy landed ("Why it matters", 4 blocks) in `src/index.html`.*

### Acceptance Criteria
- [x] 4 capability blocks (Faster response / Consistent quality / Analysts doing analyst work / Audit-ready by design) — labels ≤ 5 words, sentences ≤ 30 words, problem → outcome (verified)
- [x] Each block has a small hand-drawn inline SVG icon (no stock icons)
- [x] Layout: single column on mobile, 2-up on ≥ 768 px (CSS grid, verified in source)
- [x] Claims drawn directly from the product's stated behaviour — nothing the tool can't demonstrate

### Definition of Done
- Copy approved; responsive layout verified at 320 / 768 / 1280 px *(pending human render)*

---

## Story B3 — Proof over promotion

**Status:** IN PROGRESS | **Priority:** P1 | **Estimate:** M | **Depends on:** B2

As a skeptical visitor, I see evidence of the tool working — not testimonials or badges — so I can trust the claims.

*`<figure>` + 16:9 media frame + real caption built; **still needs a REAL artifact of the actual tool** — none was supplied and it can't be fabricated (AC forbids mockups).*

### Acceptance Criteria
- [ ] Real artifact — **blocked**: requires an actual screenshot / demo / sample I/O of the tool
- [ ] Artifact shows the actual interface/output, not a mockup — placeholder frame in place, awaiting real media
- [x] Caption written (one sentence describing an end-to-end investigation)
- [x] Media frame ready for lazy-loading (drop-in `<img loading="lazy">`/`<video>` with explicit width/height; example in source comment)

### Definition of Done
- Artifact approved as genuinely representative; page weight verified *(blocked on real product media)*
