# Shared shell partials (Story E2)

The site is static HTML with **no build step**, so the header, footer, and
`<head>` block are duplicated in every page. These are the canonical copies —
edit here first, then paste into all four pages:
`index.html`, `how-it-works.html`, `get-started.html`, `contact.html`.

## The only per-page differences

Everything else is byte-identical across pages. Per page you change:

1. `<title>` and `<meta name="description">`.
2. **Current-page marker:** add `aria-current="page"` to the one nav link that
   points at the current page (and remove it from the others). That attribute
   drives both the screen-reader announcement and the visual underline.

Nothing else varies. If you change the nav, logo, or footer, update all four.

> Optional: on PHP-capable hosting you can replace the duplicated blocks with
> `<?php include 'partials/header.php'; ?>` and pass the current page in to set
> `aria-current`. Story D2 already introduces PHP, so this is a safe upgrade.

---

## `<head>` block

```html
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<title>PAGE TITLE — Kognis</title>
<meta name="description" content="PAGE DESCRIPTION">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">

<!-- Theme bootstrap. Inline and NOT deferred: it must set data-theme before
     first paint, otherwise a dark-mode visitor sees a white flash. -->
<script>
  (function () {
    try {
      var t = localStorage.getItem("kognis-theme");
      if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
    } catch (e) { /* storage disabled — fall through to the OS preference */ }
  })();
</script>

<link rel="preload" href="assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/tokens.css">
<link rel="stylesheet" href="assets/css/base.css">
<link rel="stylesheet" href="assets/css/layout.css">
<link rel="stylesheet" href="assets/css/components.css">

<script src="assets/js/theme.js" defer></script>
<script src="assets/js/nav.js" defer></script>
<script src="assets/js/ui.js" defer></script>
<!-- contact.html only: -->
<script src="assets/js/contact.js" defer></script>
```

The four stylesheets are linked separately rather than chained with `@import`
so the browser fetches them in parallel. Order matters — tokens, then base,
then layout, then components. `assets/css/style.css` still exists as an
`@import` shim for any old reference, but it serialises the requests.

## Skip link (first focusable element, immediately after `<body>`)

```html
<a class="skip-link" href="#main">Skip to content</a>
```

## Header (see `header.html`)

The inline logo lockup lets CSS color it via `currentColor`. The nav toggle is
hidden by `layout.css` at ≥ 860 px; `nav.js` drives it below that. The
header also carries the theme toggle (`data-theme-toggle`, driven by
`theme.js`) and promotes the "Get Started" link to a button on desktop.

## Footer (see `footer.html`)

The footer is now a three-part block (brand + tagline, link list, meta row).
It is long enough that `footer.html` is the canonical copy — paste from there
rather than from this file.
