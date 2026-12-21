# Kognis Website — Backlog

Status: `TODO` | `IN PROGRESS` | `REVIEW` | `DONE`
Priority: `P1` (must have for launch) | `P2` (should have) | `P3` (nice to have)

| ID | Story | Epic | Priority | Est. | Status | Depends on |
|----|-------|------|----------|------|--------|------------|
| A2 | Brand tokens (colors, type, spacing) | A — Brand & Logo | P1 | S | REVIEW | — |
| A1 | Logo design (SVG) | A — Brand & Logo | P1 | M | REVIEW | A2 |
| A3 | Favicon & app icons | A — Brand & Logo | P2 | S | REVIEW | A1 |
| E2 | Base layout & navigation shell | E — Responsive & UX | P1 | M | REVIEW | A2 |
| B1 | Hero section | B — Home / Value | P1 | M | REVIEW | E2, [PRODUCT-INPUT] |
| B2 | Real value section | B — Home / Value | P1 | M | REVIEW | E2, [PRODUCT-INPUT] |
| B3 | Proof over promotion | B — Home / Value | P1 | M | IN PROGRESS | B2 |
| C1 | How It Works page | C — How It Works | P1 | M | REVIEW | E2 |
| D1 | Contact form (front end) | D — Contact | P1 | S | REVIEW | E2 |
| D2 | Form handler (PHP / service) | D — Contact | P1 | S | IN PROGRESS | D1 |
| E1 | Mobile-first responsive pass | E — Responsive & UX | P1 | M | TODO | B1–D1 |
| E3 | Performance & accessibility pass | E — Responsive & UX | P1 | S | TODO | E1 |
| F1 | Shared-hosting deployment | F — Deployment | P1 | S | TODO | E3 |
| F2 | SEO & meta baseline | F — Deployment | P2 | S | SUPERSEDED → G1 | B1 |
| F3 | Custom 404 page | F — Deployment | P3 | S | TODO | E2 |
| G1 | On-page SEO baseline | G — Search & Discoverability | P1 | S | REVIEW | B1, C1, D1 |
| G2 | Social sharing (OG / Twitter cards) | G — Search & Discoverability | P1 | S | REVIEW | G1, A1 |
| G3 | Structured data (JSON-LD) | G — Search & Discoverability | P2 | S | REVIEW | G1 |
| G4 | robots.txt & XML sitemap | G — Search & Discoverability | P1 | S | REVIEW | [DOMAIN] |
| G5 | Crawl & host config (.htaccess) | G — Search & Discoverability | P1 | S | TODO | F1, [DOMAIN] |
| G6 | Fast indexing & Search Console | G — Search & Discoverability | P1 | S | TODO | F1, G4 |
| G7 | Privacy-friendly analytics | G — Search & Discoverability | P2 | S | TODO | F1 |

Estimates: S = small (≤ half day), M = medium (≤ 1–2 days)

## Suggested Sprint Order

1. **Sprint 1 — Foundation:** A2 → A1 → E2 (tokens, logo, layout shell)
2. **Sprint 2 — Content:** B1 → B2 → B3 → C1 (requires product input)
3. **Sprint 3 — Contact & polish:** D1 → D2 → E1 → E3
4. **Sprint 4 — SEO (build now):** G1 → G2 → G3 → G4 (meta, cards, JSON-LD, sitemap — placeholder domain)
5. **Sprint 5 — Ship & get found:** F1 → F3 → G5 → G6 → G7 (deploy, then canonical host + indexing + analytics)

## Blockers

- ~~`[PRODUCT-INPUT]` — Kognis product definition~~ **RESOLVED (2026-07-21):** Kognis = AI SOC Analyst platform. Copy landed for B1, B2, C1.
- `[PROOF-ARTIFACT]` — B3 still needs a **real** artifact (screenshot / demo capture / sample input→output) of the actual product. Cannot be fabricated.
- Pending numbers — alert volumes, ROI multiples, and time-savings figures were intentionally left out of copy until real pilot metrics are cleared for publication.
- `[DOMAIN]` — the production domain + HTTPS are needed for Epic G's absolute URLs (canonical, sitemap, Open Graph, Search Console). Build against `https://www.kognis.example` and find-replace at deploy.
