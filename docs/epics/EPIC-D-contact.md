# EPIC D — Contact / Get Started

**Goal:** An interested user can reach us with near-zero friction, and messages reliably arrive.

---

## Story D1 — Contact form (front end)

**Status:** REVIEW | **Priority:** P1 | **Estimate:** S | **Depends on:** E2

As an interested user, I can send a message with my name, email, and text, and I get clear feedback that it worked.

*Built: `src/contact.html` (form) + `src/assets/js/contact.js` (validation + fetch submit).*

### Acceptance Criteria
- [x] Fields: name (required), email (required, `type=email` + regex), message (required, min 10 chars)
- [x] Client-side validation with inline error per field (`.field__error`), first invalid field focused — no native alert bubbles (`novalidate`)
- [x] Labels always visible (real `<label for>`, no placeholders); inputs `min-height: 44px`
- [x] Honeypot hidden field (`company`, off-screen + `aria-hidden` + `tabindex=-1`) — no CAPTCHA
- [x] On submit: button disables + "Sending…", then inline `.form__status` success/failure via `aria-live`, no page navigation
- [x] Fully keyboard-navigable; per-field errors + overall status in `aria-live` regions

### Definition of Done
- Works with JS (fetch → JSON) and degrades to normal POST to `contact.php` when JS is off (server renders an HTML result page) ✅ *(live keyboard + no-JS walkthrough pending human check)*

---

## Story D2 — Form handler (server side)

**Status:** IN PROGRESS | **Priority:** P1 | **Estimate:** S | **Depends on:** D1

As the site owner, submitted messages reach my inbox reliably from shared hosting.

*Handler written (`src/contact.php`, requires **PHP 8.0+**); inbox deliverability can only be verified on a real host.*

### Acceptance Criteria
- [x] `contact.php` using PHP `mail()` (fallback to Formspree/Web3Forms documented if deliverability is poor)
- [x] Server-side validation + sanitization of all fields; header-injection guard on name/email
- [x] Honeypot checked server-side; bot submissions get a silent success and are discarded
- [x] Rate limiting: > 3 submissions per IP / 10 min rejected (file-based bucket in temp dir)
- [x] Fallback documented: point form `action` at `config['fallback_endpoint']`, no other front-end change
- [x] No credentials committed — `config.example.php` committed, `config.php` gitignored (already in `.gitignore`)

### Definition of Done
- **PENDING (needs deployment):** test submission received in a real GoDaddy/BigRock inbox
  (or the Formspree/Web3Forms fallback verified). Cannot be confirmed from this build env.
