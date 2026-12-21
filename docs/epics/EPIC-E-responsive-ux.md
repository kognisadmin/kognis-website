# EPIC E — Responsive Design & UX

**Goal:** The site is extremely user-friendly on every screen size, fast on slow connections, and accessible by default.

---

## Story E2 — Base layout & navigation shell

**Status:** REVIEW | **Priority:** P1 | **Estimate:** M | **Depends on:** A2

As any user, I can reach every page in one tap or click, and every page shares the same consistent frame.

*(Built first so all content stories land inside it — hence listed before E1.)*

### Acceptance Criteria
- [x] Shared header: inline logo lockup (links home) + nav links (Home, How It Works, Get Started, Contact)
- [x] On < 768 px: hamburger toggle (vanilla JS, **29 lines**), full-width panel, closes on link tap and Escape (returns focus to the toggle)
- [x] Visible current-page indicator — `aria-current="page"` + colour **and** underline (not colour alone)
- [x] Shared footer: minimal — copyright + contact link; no link farm
- [x] Skip-to-content link as the first focusable element (`href="#main"`)
- [x] Semantic landmarks: `<header> <nav aria-label="Primary"> <main id="main"> <footer>`
- [x] Shared `style.css` importing `tokens.css`; identical head/nav/footer markup across all four pages — documented copy-paste blocks in `docs/partials/`

### Definition of Done
- Shell markup verified byte-identical across `index`, `how-it-works`, `get-started`, `contact`
  (only `<title>`/description + the `aria-current` marker differ) ✅
- `style.css` fully tokenised — no hard-coded colours (added `--color-on-primary`) ✅
- *Pending human pass: live cross-browser render + keyboard-navigation walkthrough → DONE.
  No headless browser in the build env, so this couldn't be automated.*

### Pages created (shell only; content lands via B/C/D stories)
`src/index.html`, `src/how-it-works.html`, `src/get-started.html`, `src/contact.html`,
`src/assets/css/style.css`, `src/assets/js/nav.js`, `docs/partials/{README,header,footer}.html`

---

## Story E1 — Mobile-first responsive pass

**Status:** TODO | **Priority:** P1 | **Estimate:** M | **Depends on:** B1–D1 complete

As a mobile user, everything is readable and tappable without zooming or horizontal scrolling.

### Acceptance Criteria
- [ ] CSS written mobile-first; breakpoints at 480 px, 768 px, 1024 px (`min-width` queries only)
- [ ] No horizontal scroll at any width from 320 px to 1920 px
- [ ] Tap targets ≥ 44 × 44 px; body text ≥ 16 px on mobile
- [ ] Line length capped at ~70 characters on wide screens (`--max-width` container)
- [ ] Images responsive (`max-width: 100%`, explicit `width`/`height` attributes to prevent layout shift)
- [ ] Verified on real iOS Safari and Android Chrome, not just devtools emulation

### Definition of Done
- Checked at 320 / 375 / 480 / 768 / 1024 / 1440 px; no overflow, no illegible text

---

## Story E3 — Performance & accessibility pass

**Status:** TODO | **Priority:** P1 | **Estimate:** S | **Depends on:** E1

As a user on a slow connection or using assistive technology, the site loads fast and works fully.

### Acceptance Criteria
- [ ] Each page ≤ 500 KB total transfer; images in WebP with fallback where needed
- [ ] Lighthouse: Performance ≥ 90, Accessibility ≥ 90, Best Practices ≥ 90 (mobile profile)
- [ ] JS deferred (`defer`); no render-blocking third-party scripts; zero external trackers
- [ ] All images have meaningful `alt` text (or `alt=""` if decorative)
- [ ] Focus states visible on all interactive elements; color is never the only indicator
- [ ] `prefers-reduced-motion` respected for any animation/smooth-scroll

### Definition of Done
- Lighthouse report saved to `docs/lighthouse/` and scores meet thresholds
