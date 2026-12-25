/* Kognis: header navigation. The hamburger opens the panel on phones, and
   the Products and Resources buttons open their menus at every width. */
(function () {
  "use strict";
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (!toggle || !nav) return;
  var menus = nav.querySelectorAll(".site-nav__btn");

  function closeMenus(except) {
    menus.forEach(function (b) {
      if (b !== except) b.setAttribute("aria-expanded", "false");
    });
  }

  function setOpen(open) {
    toggle.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("is-open", open);
    if (!open) closeMenus();
  }

  toggle.addEventListener("click", function () {
    setOpen(toggle.getAttribute("aria-expanded") !== "true");
  });

  menus.forEach(function (b) {
    b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") !== "true";
      closeMenus();
      b.setAttribute("aria-expanded", String(open));
    });
  });

  nav.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false); // close on link tap
  });

  document.addEventListener("click", function (e) {
    if (!nav.contains(e.target)) closeMenus();
  });

  // Tabbing past the last link closes the menu instead of leaving it open.
  nav.addEventListener("focusout", function (e) {
    if (e.relatedTarget && !nav.contains(e.relatedTarget)) closeMenus();
  });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = nav.querySelector('.site-nav__btn[aria-expanded="true"]');
    if (open) {
      closeMenus();
      open.focus();
    } else if (toggle.getAttribute("aria-expanded") === "true") {
      setOpen(false);
      toggle.focus(); // return focus to the control
    }
  });
})();
