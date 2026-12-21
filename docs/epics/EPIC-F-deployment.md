# EPIC F — Deployment (Shared Hosting)

**Goal:** Publishing is a plain file upload — no build server, no runtime dependencies beyond optional PHP.

---

## Story F1 — Shared-hosting deployment

**Status:** TODO | **Priority:** P1 | **Estimate:** S | **Depends on:** E3

As the site owner, I can publish the site by uploading files to `public_html` via cPanel File Manager or FTP.

### Acceptance Criteria
- [ ] `src/` contents deploy as-is; no build step required on the server
- [ ] HTTPS enabled via the host's free SSL (Let's Encrypt / AutoSSL); `.htaccess` redirects HTTP → HTTPS and `www` → apex (or vice versa, pick one)
- [ ] `.htaccess` sets long cache headers for `/assets/` and gzip/deflate compression
- [ ] Clean URLs decision documented: either keep `.html` extensions or strip them via `.htaccess` rewrite — one approach, applied consistently
- [ ] Deployment checklist written in `docs/DEPLOY.md` (upload steps, SSL check, form test)
- [ ] Post-deploy smoke test: all four pages load, nav works, form submits, favicon shows

### Definition of Done
- Live site verified on the actual GoDaddy/BigRock account over HTTPS

---

## Story F2 — SEO & meta baseline — **SUPERSEDED → Epic G**

**Status:** SUPERSEDED (2026-07-21) | **Priority:** P2 | **Estimate:** S | **Depends on:** B1

> This story is absorbed and expanded by **[Epic G — Search, Social & Discoverability](EPIC-G-seo-discoverability.md)**:
> meta baseline → G1, social cards → G2, robots/sitemap → G4, canonical/host → G5, plus
> structured data (G3), fast indexing/Search Console (G6), and analytics (G7).
> Do the SEO work in Epic G; this entry is kept only for traceability.

---

## Story F3 — Custom 404 page

**Status:** TODO | **Priority:** P3 | **Estimate:** S | **Depends on:** E2

As a user who hits a broken link, I land on a helpful branded page instead of the host's default error.

### Acceptance Criteria
- [ ] `404.html` using the shared layout, one line of plain-language explanation, links to Home and Contact
- [ ] Wired via `.htaccess`: `ErrorDocument 404 /404.html`

### Definition of Done
- Visiting a nonexistent URL on the live host shows the branded page with a real 404 status code
