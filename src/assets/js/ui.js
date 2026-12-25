/* Kognis — scroll-driven UI enhancements.

   Two things, both pure progressive enhancement:
     1. Sticky-header hairline — appears only once the page has scrolled.
     2. Scroll reveal for [data-reveal] elements.

   Content is fully visible by default. This script only applies the hidden
   start state after confirming it can also remove it, so no-JS visitors,
   unsupported browsers and reduced-motion users always see everything. */
(function () {
  "use strict";

  var root = document.documentElement;
  var reduced = window.matchMedia
    && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* --- 1. Sticky header ---------------------------------------------------
     A zero-height sentinel above the header is cheaper than a scroll
     listener: the observer only fires when the page crosses the threshold. */
  function stickyHeader() {
    var header = document.querySelector(".site-header");
    if (!header || !("IntersectionObserver" in window)) return;

    var sentinel = document.createElement("div");
    sentinel.setAttribute("aria-hidden", "true");
    sentinel.style.cssText = "position:absolute;top:0;left:0;width:1px;height:1px;pointer-events:none";
    document.body.prepend(sentinel);

    new IntersectionObserver(function (entries) {
      header.classList.toggle("is-stuck", !entries[0].isIntersecting);
    }, { threshold: 0 }).observe(sentinel);
  }

  /* --- 2. Scroll reveal ---------------------------------------------------- */
  var STAGGER = 55;    // ms between siblings
  var MAX_DELAY = 260; // never make the last item of a wave feel late

  function scrollReveal() {
    if (reduced || !("IntersectionObserver" in window)) return;

    var items = document.querySelectorAll("[data-reveal]");
    if (!items.length) return;

    // Stagger is scoped per parent, so each grid or list animates as its
    // own wave rather than one long queue down the page.
    var counters = new WeakMap();
    for (var i = 0; i < items.length; i++) {
      var el = items[i];
      var parent = el.parentNode;
      var n = counters.get(parent) || 0;
      counters.set(parent, n + 1);
      el.style.setProperty("--reveal-delay", Math.min(n * STAGGER, MAX_DELAY) + "ms");
    }

    // Only now opt the document in — this attribute is what applies the
    // hidden start state in components.css.
    root.setAttribute("data-reveal-ready", "");

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-revealed");
        observer.unobserve(entry.target); // reveal once, never re-hide
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });

    for (var j = 0; j < items.length; j++) observer.observe(items[j]);
  }

  /* --- 3. Hero diagram ----------------------------------------------------
     The SVG is already fully drawn in its final state; this only switches
     the CSS animation on. `is-playing` latches once so the entrance never
     replays, while `is-onscreen` toggles so the ambient loop pauses when
     the hero is scrolled past — no wasted battery on mobile. */
  function heroDiagram() {
    var svg = document.querySelector("[data-hero-anim]");
    if (!svg || reduced || !("IntersectionObserver" in window)) return;

    new IntersectionObserver(function (entries) {
      var visible = entries[0].isIntersecting;
      svg.classList.toggle("is-onscreen", visible);
      if (visible) svg.classList.add("is-playing");
    }, { threshold: 0.15 }).observe(svg);
  }

  /* --- 4. Enquiries --------------------------------------------------------
     The site is static, so a form opens the visitor's email app. Many people
     read email in a browser and have no such app, so the same message is also
     offered in Gmail, in Outlook and as text to copy. */
  window.kognisCopy = function (text, done) {
    if (!navigator.clipboard) { done(false); return; }
    navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
  };

  window.kognisMail = function (subject, body, status) {
    var to = "admin@getkognis.com", s = encodeURIComponent(subject), b = encodeURIComponent(body);
    window.location.href = "mailto:" + to + "?subject=" + s + "&body=" + b;

    status.className = "form__status form__status--ok";
    status.textContent = "Your message is ready in your email app. Press Send there to finish. No email app? Use one of these:";
    var row = document.createElement("span");
    row.className = "form__ways";
    [["Open in Gmail", "https://mail.google.com/mail/?view=cm&fs=1&to=" + to + "&su=" + s + "&body=" + b],
     ["Open in Outlook", "https://outlook.office.com/mail/deeplink/compose?to=" + to + "&subject=" + s + "&body=" + b]].forEach(function (w) {
      var a = document.createElement("a");
      a.className = "btn btn--secondary";
      a.href = w[1];
      a.target = "_blank";
      a.rel = "noopener";
      a.textContent = w[0];
      row.appendChild(a);
    });
    var c = document.createElement("button");
    c.type = "button";
    c.className = "btn btn--secondary";
    c.textContent = "Copy message";
    c.addEventListener("click", function () {
      window.kognisCopy("To: " + to + "\nSubject: " + subject + "\n\n" + body, function (ok) {
        c.textContent = ok ? "Copied" : "Copying is blocked here";
      });
    });
    row.appendChild(c);
    status.appendChild(row);
    status.scrollIntoView({ block: "center" });
  };

  function init() {
    stickyHeader();
    scrollReveal();
    heroDiagram();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
