/* Kognis — launch countdown and mail forms (siem.html, partners.html, 3am-test.html).
   Progressive enhancement: without JS the launch date still shows and the
   forms fall back to the browser's own mailto: handling. */
(function () {
  "use strict";

  /* --- Countdown ----------------------------------------------------------
     Counts to midnight on launch day in the visitor's own time zone. Once the
     date has passed the clock hides, so it never claims the product is out. */
  document.querySelectorAll("[data-countdown]").forEach(function (box) {
    var d = box.getAttribute("data-countdown").split("-");
    var target = new Date(+d[0], d[1] - 1, +d[2]).getTime();
    var clock = box.querySelector(".countdown__clock");
    var units = [["days", 86400], ["hours", 3600], ["minutes", 60], ["seconds", 1]];
    var timer;

    function tick() {
      var left = Math.floor((target - Date.now()) / 1000);
      clock.hidden = left <= 0;
      if (left <= 0) { clearInterval(timer); return; }
      units.forEach(function (u) {
        var n = Math.floor(left / u[1]);
        left -= n * u[1];
        clock.querySelector('[data-unit="' + u[0] + '"]').textContent = (n < 10 ? "0" : "") + n;
      });
    }
    timer = setInterval(tick, 1000);
    tick();
  });

  /* --- Mail forms ---------------------------------------------------------
     Same behaviour as the contact form: validate, then open the visitor's
     email app with the message ready. Nothing is sent from the page. */
  document.querySelectorAll("[data-mailform]").forEach(function (form) {
    var status = form.querySelector(".form__status");
    var controls = Array.prototype.slice.call(form.querySelectorAll("input, select, textarea"));

    function check(el) {
      var v = el.value.trim();
      var bad = el.required && (!v || (el.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)));
      var err = document.getElementById(el.id + "-error");
      if (err) {
        err.textContent = bad ? el.getAttribute("data-error") : "";
        el.setAttribute("aria-invalid", bad ? "true" : "false");
      }
      return !bad;
    }

    controls.forEach(function (el) {
      el.addEventListener("input", function () {
        if (el.getAttribute("aria-invalid") === "true") check(el);
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.className = "form__status";
      status.textContent = "";
      var bad = controls.filter(function (el) { return !check(el); });
      if (bad.length) { bad[0].focus(); return; }

      var body = controls.filter(function (el) { return el.value.trim(); }).map(function (el) {
        return el.name + ": " + el.value.trim();
      }).join("\n");
      window.kognisMail(form.getAttribute("data-mailform"), body, status);
    });
  });
})();
