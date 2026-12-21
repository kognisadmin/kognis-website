# EPIC G — Search, Social & Discoverability

**Goal:** Kognis is found. The moment the site goes live, Google can crawl and index
every page, results look trustworthy (rich titles, descriptions, and previews), links
shared on Slack/LinkedIn/X render a proper card, and we can see the visitors arriving —
all without adding invasive third-party trackers.

> **BLOCKER `[DOMAIN]`:** absolute URLs (canonical tags, `sitemap.xml`, Open Graph
> `og:url`/`og:image`, Search Console) need the final production domain + HTTPS.
> Until it's chosen, build against the placeholder `https://www.kognis.example` and do a
> single find-replace at deploy. Depends on **F1 (shared-hosting deployment)** being live.

> **Relationship to F2:** the old `F2 — SEO & meta baseline` is **superseded by G1**;
> its scope is absorbed and expanded here.

**Principle:** keep it honest and light. No keyword stuffing, no cloaking, no doorway
pages. Any measurement must respect the site's "zero invasive trackers" stance (Epic E3).

---

## Story G1 — On-page SEO baseline

**Status:** REVIEW | **Priority:** P1 | **Estimate:** S | **Depends on:** B1, C1, D1 (content in place)

*Built: unique titles (≤ 45c) + descriptions (≤ 152c), self-referencing canonical + `robots` meta on all 4 pages (placeholder domain). Lighthouse SEO check at deploy → DONE.*

As a search engine, I can read each page's intent unambiguously, so I rank it for the right queries.

### Acceptance Criteria
- [ ] Unique, descriptive `<title>` (≤ 60 chars) and `<meta name="description">` (≤ 155 chars) per page
- [ ] Exactly one `<h1>` per page; logical `h2/h3` outline (already true from E2/B/C)
- [ ] `<html lang="en">`, `<meta charset>`, responsive viewport (already present)
- [ ] `<link rel="canonical">` self-referencing absolute URL on every page
- [ ] Meaningful `alt` text on all informative images; `alt=""` on decorative
- [ ] Descriptive, lowercase, hyphenated file/URL names (already: `how-it-works.html` etc.)
- [ ] `<meta name="robots" content="index,follow">` (and a documented `noindex` switch for staging)

### Definition of Done
- Every page passes a Lighthouse SEO audit ≥ 95 and has no duplicate titles/descriptions

---

## Story G2 — Social sharing (Open Graph & Twitter Cards)

**Status:** REVIEW | **Priority:** P1 | **Estimate:** S | **Depends on:** G1, A1 (brand)

*Built: OG + Twitter tags on all 4 pages; hand-built `og-cover.png` (1200×630, monogram + wordmark) + `og-cover.svg` source. Validate in social debuggers once live → DONE.*

As someone sharing a Kognis link, I get a clean branded preview card instead of a bare URL.

### Acceptance Criteria
- [ ] Open Graph tags on every page: `og:type`, `og:title`, `og:description`, `og:url`, `og:image`, `og:site_name`
- [ ] Twitter Card tags: `twitter:card=summary_large_image`, title, description, image
- [ ] A `1200×630` share image (`assets/img/og-cover.png`) — on-brand red/white/grey, hand-built (not stock)
- [ ] Per-page `og:title`/`og:description` mirror the page's own title/description
- [ ] Validated in the Facebook Sharing Debugger and X Card Validator

### Definition of Done
- A shared link renders a correct large-image card on LinkedIn, Slack, and X

---

## Story G3 — Structured data (JSON-LD)

**Status:** REVIEW | **Priority:** P2 | **Estimate:** S | **Depends on:** G1

As Google, I can understand the entity and page types, so I can show rich results.

*Built: valid JSON-LD on all pages — Organization + WebSite + SoftwareApplication (home), Organization + BreadcrumbList (interior). Run Rich Results Test on live URLs → DONE.*

### Acceptance Criteria
- [ ] `Organization` schema (name, logo, url, sameAs social links) sitewide
- [ ] `WebSite` schema on the home page
- [ ] `SoftwareApplication` schema describing Kognis (category: SecurityApplication)
- [ ] `BreadcrumbList` on interior pages
- [ ] If an FAQ section is added, `FAQPage` schema for it
- [ ] All emitted as `<script type="application/ld+json">`; passes Google Rich Results Test with no errors

### Definition of Done
- Google Rich Results Test reports valid items and zero errors on every page

---

## Story G4 — robots.txt & XML sitemap

**Status:** REVIEW | **Priority:** P1 | **Estimate:** S | **Depends on:** [DOMAIN]

As a crawler, I know what to fetch and where the map of the site is.

*Built: `src/robots.txt` (allow all + Sitemap line) and `src/sitemap.xml` (4 pages, well-formed). Confirm reachable at web root after deploy → DONE.*

### Acceptance Criteria
- [ ] `robots.txt` at web root: allows crawling, points to `Sitemap:` absolute URL, blocks nothing needed for indexing
- [ ] `sitemap.xml` listing all four canonical pages with `<loc>` and `<lastmod>`
- [ ] Sitemap referenced from `robots.txt` and kept in sync when pages are added
- [ ] No accidental `Disallow: /` carried over from staging

### Definition of Done
- `robots.txt` and `sitemap.xml` reachable at the root and validate against the sitemaps.org schema

---

## Story G5 — Crawl & host configuration (.htaccess)

**Status:** TODO | **Priority:** P1 | **Estimate:** S | **Depends on:** F1, [DOMAIN]

As a visitor and a crawler, I always land on one canonical, secure URL — fast.

### Acceptance Criteria
- [ ] Force HTTPS (301 from http → https)
- [ ] Canonicalize host (pick www or non-www; 301 the other) to avoid duplicate-content splits
- [ ] Optional pretty URLs (301 `/how-it-works.html` → `/how-it-works`), consistent with canonical tags
- [ ] `gzip`/Brotli compression + long `Cache-Control` for static assets (perf = ranking)
- [ ] Security headers that don't block indexing (no `X-Robots-Tag: noindex` in prod)
- [ ] Custom 404 wired (coordinates with F3) returns HTTP 404, not 200

### Definition of Done
- Redirects verified with `curl -I`; a single canonical URL resolves; assets served compressed

---

## Story G6 — Fast indexing & Search Console

**Status:** TODO | **Priority:** P1 | **Estimate:** S | **Depends on:** F1, G4 (live domain + sitemap)

As the site owner, Google discovers and indexes the site within days of launch, not weeks.

### Acceptance Criteria
- [ ] Verify the property in Google Search Console (DNS TXT or `<meta>`/HTML-file method — documented)
- [ ] Submit `sitemap.xml` in Search Console; confirm "Success" and pages discovered
- [ ] Use "URL Inspection → Request indexing" for the home page and key pages
- [ ] Bing Webmaster Tools + IndexNow key file for near-instant Bing/other coverage
- [ ] Verify mobile-friendliness and live-URL crawl in Search Console (no blocked resources)

### Definition of Done
- Search Console shows the property verified, sitemap accepted, and `site:DOMAIN` returns the pages

---

## Story G7 — Privacy-friendly analytics (measure & grow)

**Status:** TODO | **Priority:** P2 | **Estimate:** S | **Depends on:** F1

As the site owner, I can see how many visitors arrive and from where — without invasive tracking.

### Acceptance Criteria
- [ ] Cookieless, GDPR-friendly analytics (e.g. Plausible, Fathom, or Cloudflare Web Analytics) — no consent banner needed
- [ ] Single deferred script; no impact on the E3 performance budget; no PII collected
- [ ] Tracks pageviews + referrers + top pages; goal event on contact-form submit
- [ ] Documented opt-out; consistent with the "zero invasive trackers" principle (choose a first-party/cookieless tool, not GA-with-ads-signals)

### Definition of Done
- Dashboard receives live traffic after deploy; Lighthouse Best-Practices unaffected

---

## What can be built now vs. at deploy

- **Now (against placeholder domain):** G1 meta/canonical, G2 tags + share image, G3 JSON-LD, G4 `robots.txt`/`sitemap.xml`, G5 `.htaccess` — all committed with `https://www.kognis.example` and a one-line find-replace noted for deploy.
- **At/after deploy (needs live domain):** G5 verification, G6 Search Console + IndexNow, G7 analytics account.
