/* Kognis — contact form (Story D1).
   Progressive enhancement: with JS we validate inline and submit via fetch;
   with JS disabled the browser's own mailto: form handling is used. */
(function () {
  "use strict";
  var form = document.getElementById("contact-form");
  if (!form) return;

  var status = document.getElementById("form-status");
  var btn = document.getElementById("submit-btn");

  var fields = {
    name: {
      el: document.getElementById("name"),
      err: document.getElementById("name-error"),
      check: function (v) { return v.trim() ? "" : "Please enter your name."; }
    },
    email: {
      el: document.getElementById("email"),
      err: document.getElementById("email-error"),
      check: function (v) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim())
          ? "" : "Please enter a valid email address.";
      }
    },
    message: {
      el: document.getElementById("message"),
      err: document.getElementById("message-error"),
      check: function (v) {
        return v.trim().length >= 10
          ? "" : "Message must be at least 10 characters.";
      }
    }
  };

  function setError(f, msg) {
    f.err.textContent = msg;
    f.el.setAttribute("aria-invalid", msg ? "true" : "false");
    return !msg;
  }

  function validateAll() {
    var ok = true, firstBad = null;
    Object.keys(fields).forEach(function (k) {
      var f = fields[k];
      if (!setError(f, f.check(f.el.value))) {
        ok = false;
        if (!firstBad) firstBad = f.el;
      }
    });
    if (firstBad) firstBad.focus();
    return ok;
  }

  // Clear a field's error as the user corrects it.
  Object.keys(fields).forEach(function (k) {
    var f = fields[k];
    f.el.addEventListener("input", function () {
      if (f.el.getAttribute("aria-invalid") === "true") setError(f, f.check(f.el.value));
    });
  });

  function setStatus(kind, msg) {
    status.className = "form__status" + (kind ? " form__status--" + kind : "");
    status.textContent = msg;
  }

  // The site is static (GitHub Pages), so "sending" opens the visitor's email
  // app with a ready-to-send message to the licensing address.
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    setStatus("", "");
    if (!validateAll()) return;
    if (form.company && form.company.value) return; // honeypot

    var topic = document.getElementById("topic");
    var subject = "Kognis: " + (topic ? topic.value : "Website enquiry");
    var body = fields.message.el.value.trim() + "\n\n" +
      fields.name.el.value.trim() + "\n" + fields.email.el.value.trim();
    window.location.href = "mailto:admin@getkognis.com?subject=" +
      encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    setStatus("ok", "Your email app should open with the message ready. If it doesn't, email admin@getkognis.com directly.");
  });
})();
