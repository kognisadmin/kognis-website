# EPIC C — How It Works

**Goal:** A new user understands the end-to-end flow of using Kognis in under 90 seconds of reading.

---

## Story C1 — Steps walkthrough page

**Status:** REVIEW | **Priority:** P1 | **Estimate:** M | **Depends on:** E2, [PRODUCT-INPUT]

As a new user, I see a numbered walkthrough from start to result, so I know exactly what using Kognis involves before I commit.

*Built in `src/how-it-works.html` from the supplied product flow.*

### Acceptance Criteria
- [x] 4 steps (Connect / Investigate / Humans in command / Shadow mode), each: number badge + title (≤ 4 words) + sentence (≤ 25 words) + inline SVG visual (verified)
- [x] Steps describe user actions and tool response — no abstract benefits language
- [x] Page ≈ 150 words (excl. captions) — well under the 220-word / 90-second budget (verified)
- [x] Vertical timeline on mobile; horizontal stepped layout at ≥ 1024 px (CSS)
- [x] Ends with a CTA "Start your shadow-mode trial" → `get-started.html`
- [x] Semantic markup: `<ol class="steps">` for the steps

### Definition of Done
- Walkthrough validated against the real tool flow (steps taken directly from product input; no invented steps) ✅; responsive at 320 / 768 / 1280 px *(pending human render)*
