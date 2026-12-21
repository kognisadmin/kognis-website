/* Kognis — colour theme control.

   Pairs with the inline bootstrap in each page's <head>, which sets
   data-theme before first paint so there is no flash of the wrong theme.
   This file only wires up the toggle button and keeps it in sync.

   Storage contract: localStorage["kognis-theme"] is "light", "dark", or
   absent. Absent means "follow the OS", which is the default. */
(function () {
  "use strict";

  var KEY = "kognis-theme";
  var root = document.documentElement;
  var media = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function stored() {
    try {
      var v = localStorage.getItem(KEY);
      return v === "light" || v === "dark" ? v : null;
    } catch (e) {
      return null; // private mode / storage disabled
    }
  }

  function systemTheme() {
    return media && media.matches ? "dark" : "light";
  }

  function current() {
    return root.getAttribute("data-theme") || systemTheme();
  }

  function apply(theme, persist) {
    root.setAttribute("data-theme", theme);
    if (persist) {
      try { localStorage.setItem(KEY, theme); } catch (e) { /* non-fatal */ }
    }
    syncButtons(theme);
  }

  function syncButtons(theme) {
    var next = theme === "dark" ? "light" : "dark";
    var label = "Switch to " + next + " theme";
    var buttons = document.querySelectorAll("[data-theme-toggle]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-label", label);
      buttons[i].setAttribute("title", label);
      // Not aria-pressed: this is a mode switch between two named states,
      // so the accessible name carries the meaning more clearly.
      buttons[i].setAttribute("data-theme-state", theme);
    }
  }

  // Follow the OS while the visitor has not made an explicit choice.
  if (media) {
    var onChange = function () {
      if (!stored()) {
        root.setAttribute("data-theme", systemTheme());
        syncButtons(systemTheme());
      }
    };
    if (media.addEventListener) media.addEventListener("change", onChange);
    else if (media.addListener) media.addListener(onChange);
  }

  function init() {
    syncButtons(current());

    document.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("[data-theme-toggle]") : null;
      if (!btn) return;
      apply(current() === "dark" ? "light" : "dark", true);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
