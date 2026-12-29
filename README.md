# Kognis Website

A minimal, value-first website for the **Kognis** tool. No marketing fluff — the site exists to express what the tool actually does.

## Objectives

1. Minimal pages: Home, How It Works, Pricing, Download, Get Started, Contact
2. Communicate real value, not marketing content
3. Extremely user-friendly, fully responsive (mobile-first)
4. Simple, original logo with no similarity to existing marks
5. Deployable on shared hosting (GoDaddy / BigRock) — static HTML/CSS/JS + optional PHP for the contact form
6. Found easily — crawlable and indexable from launch, with clean search results and social preview cards (Epic G)

## Tech Stack

| Layer | Choice |
|---|---|
| Markup | Static HTML5 |
| Styling | Handwritten CSS (Flexbox/Grid, media queries, CSS custom properties) |
| Interactivity | Vanilla JavaScript (deferred, minimal) |
| Contact form | `mailto:` to admin@getkognis.com (static host has no PHP) |
| Logo & icons | Inline SVG |
| Hosting | GitHub Pages at https://getkognis.com (`.github/workflows/pages.yml` publishes `src/` on push to `main`) |

**No build step. No frameworks. No server-side runtime beyond optional PHP.**

## Turning the free download on

The Community download is switched **off** (pages say "coming soon" and offer a notify-me email). When the Community release is ready:

1. Set `DOWNLOAD_ENABLED = True` in `tools/build_site.py`.
2. Run `python3 tools/build_site.py src` from the repo root.
3. Review, commit and push to `main`. GitHub Pages redeploys automatically.

## Search engines

- Paste the Google Search Console and Bing Webmaster Tools codes into `GOOGLE_SITE_VERIFICATION` and `BING_SITE_VERIFICATION` in `tools/build_site.py`.
- Update `LASTMOD` there when content changes.
- After each deploy, run `python3 tools/indexnow.py src` to tell Bing and other IndexNow engines. Google reads `sitemap.xml` through Search Console.
- Menus for all three products live in `tools/site_nav.py`.

## Repository Structure

```
kognis/
├── README.md               ← this file
├── BACKLOG.md              ← full backlog index with status tracking
├── docs/
│   └── epics/              ← one file per epic, stories inside
│       ├── EPIC-A-brand-logo.md
│       ├── EPIC-B-home-value.md
│       ├── EPIC-C-how-it-works.md
│       ├── EPIC-D-contact.md
│       ├── EPIC-E-responsive-ux.md
│       ├── EPIC-F-deployment.md
│       └── EPIC-G-seo-discoverability.md
├── src/                    ← website source (HTML/CSS/JS) — created during development
│   ├── assets/
│   │   ├── css/
│   │   ├── js/
│   │   └── img/
│   └── (html pages)
└── .gitignore
```

## Getting Started

```bash
# Unzip, then inside the kognis/ folder:
git init
git add .
git commit -m "chore: initial backlog and project scaffold"
```

Pick stories from `BACKLOG.md` in priority order. Each story lists acceptance criteria and a definition of done.

## Story Conventions

- **ID format:** `<EPIC>-<number>`, e.g. `B1`
- **Status values:** `TODO` → `IN PROGRESS` → `REVIEW` → `DONE`
- Update the status both in the epic file and in `BACKLOG.md`
- One git commit per story where practical: `feat(B1): hero section`

## Open Item (blocks B1–B3 copywriting)

The product definition of Kognis — the problem it solves, target users, and top capabilities — is still needed to write the real copy. Placeholders are marked `[PRODUCT-INPUT]` in the epic files. Layout and structure work can proceed in parallel.

## Turning visit analytics on

The site uses [Umami Cloud](https://cloud.umami.is) (free Hobby plan, cookie-less) to count visits and clicks on the Download, Get the free edition and Notify me buttons. Until a website ID is set, no analytics script is on the site and `privacy.html` says so.

1. In Umami Cloud, add a website with domain `getkognis.com` and copy its Website ID.
2. Set `ANALYTICS_WEBSITE_ID = "<id>"` in `tools/build_site.py`.
3. Run `python3 tools/build_site.py src`, commit and push. The privacy page switches to the full disclosure automatically.

Button clicks show in Umami under **Events** as `Download button`, `Notify me` and (once downloads are on) `Download file`, each with a `page` property.

## Community update check

`/version.json` (`{"version": "x.y.z"}`) tells installed Kognis Community apps the latest release. Bump `COMMUNITY_VERSION` in `tools/build_site.py`, run the script, commit and push with each release. It is not in the sitemap.

## Live demo

`demo.html` is off until `TURNSTILE_SITE_KEY` in `tools/demo_page.py` is set. Then run `python3 tools/build_site.py src`, and the page, its links and its privacy section appear.

The demo files, the sign-up checks and the visitor report live in the `kognis-demo-access` folder, which is **not** in this repository. This repository's content is public on the website, so never copy a demo file into it.
