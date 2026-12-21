# EPIC A — Brand & Logo

**Goal:** Kognis has a simple, original visual identity that works at every size and carries through the whole site.

---

## Story A1 — Logo design

**Status:** REVIEW | **Priority:** P1 | **Estimate:** M | **Depends on:** A2

As a visitor, I instantly recognize Kognis by a simple, original mark so that the brand feels credible and memorable.

**Design rationale (v2, chosen 2026-07-21):** a rounded-square monogram — a white
constructed "K" (stem + two round-capped arms from a central junction) on the
signal-red brand square. Picked by the client from 5 options; reads cleanly at every
size and is app-icon-native. Red/white/grey palette suits the SOC/security domain.
*(v1 was a monochrome node-graph "K"; replaced at the client's request.)*

### Acceptance Criteria
- [x] Geometric/abstract mark — constructed "K" + node/connection motif (cognition theme)
- [x] Delivered as a single hand-authored SVG, under 5 KB, no embedded rasters (`logo.svg` ~0.7 KB)
- [x] Works in pure monochrome — mark uses `currentColor` (one color on any background); color is optional
- [x] Legible at 24 px (favicon) and clean at 200 px (header) — verified via rasterized renders
- [x] Horizontal lockup variant: mark + "Kognis" wordmark (`logo-lockup.svg`)
- [x] Originality check performed — geometric K-as-graph; no gradient/mascot/globe cliché; not derivative of common tech marks
- [x] No filters/gradients; flat strokes + circles only (renders identically everywhere)

### Definition of Done
- `src/assets/img/logo.svg` (mark) and `logo-lockup.svg` (mark + wordmark) committed ✅
- Renders correctly in Chrome, Firefox, Safari, and Android/iOS browsers — SVG uses only
  `<line>`/`<circle>` + `currentColor`, universally supported *(final human cross-browser sign-off pending → DONE)*

---

## Story A2 — Brand tokens

**Status:** REVIEW | **Priority:** P1 | **Estimate:** S | **Depends on:** —

As a developer, I have one CSS file defining the brand palette, typography, and spacing so every page stays consistent without duplication.

### Acceptance Criteria
- [x] CSS custom properties in `src/assets/css/tokens.css`:
  - [x] `--color-primary` #d7261e (signal red), `--color-primary-dark` #b31e17, `--color-text` #17191c, `--color-text-muted` #5c626b, `--color-bg` #ffffff, `--color-surface` #f5f6f7, `--color-border` #e4e5e8 *(red/white/grey palette, chosen 2026-07-21)*
  - [x] `--font-body`, `--font-heading` (system stack; weights 400/700 — max 2)
  - [x] Spacing scale: `--space-1` … `--space-8` (4 px base)
  - [x] `--radius`, `--shadow-sm`, `--max-width` (1100 px)
- [x] All text/background combinations pass WCAG AA contrast — verified (red palette): text/bg 17.6:1, muted/bg 6.2:1, muted/surface 5.7:1, white/primary 5.0:1, primary/bg 5.0:1 (all ≥ 4.5:1)
- [x] A `tokens-preview.html` page renders swatches, contrast table, and type samples for review

### Definition of Done
- Tokens file committed ✅; no hard-coded colors allowed in later stories.
  *(Preview-page human approval pending → move to DONE.)*
- Bonus: `prefers-color-scheme: dark` token overrides included for future use.

---

## Story A3 — Favicon & app icons

**Status:** REVIEW | **Priority:** P2 | **Estimate:** S | **Depends on:** A1

As a user with multiple tabs open, I can spot the Kognis tab by its favicon.

### Acceptance Criteria
- [x] `favicon.svg` (preferred) — white "K" on the red brand square, rounded corners
- [x] `favicon.ico` fallback — multi-res 16 + 32 px (regenerated for the red monogram)
- [x] `apple-touch-icon.png` (180 px) — full-bleed red square (iOS applies its own corner mask)
- [ ] Linked in the shared `<head>` of every page — **deferred to E2** (no pages exist yet);
      snippet below is ready to paste into the shared shell.

### `<head>` snippet (for E2 to include on every page)
```html
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
```

### Definition of Done
- Icon files committed ✅. Visibility in browser tab / iOS "Add to Home Screen" / Android
  is confirmed once E2 wires the `<head>` snippet into the page shell.
