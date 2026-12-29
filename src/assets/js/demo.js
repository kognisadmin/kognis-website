/* Kognis: demo sign-up, demo login and the demo itself (demo.html).
   The demo comes from the Kognis demo service only after sign-in, and runs in a sandboxed frame
   that cannot reach this page. It reports which of its pages is open; this script passes that on. */
(function () {
  "use strict";
  var root = document.getElementById("demo");
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var API = root.dataset.api, status = $("demo-status");
  // The phone step is only on the page while text message codes are switched on.
  var steps = ["step-start", "step-email", "step-phone", "step-login"].filter($);
  var only = ""; // the one product this sign-up is for, when the visitor came from its page
  var signupId = "", login = null, captcha = "", widget = null, session = null;

  function say(text, bad) {
    status.className = "form__status" + (text ? " form__status--" + (bad ? "error" : "ok") : "");
    status.textContent = text;
  }
  function fieldError(id, text) {
    var err = $(id + "-error"), el = $(id);
    if (err) err.textContent = text;
    if (el && el.matches("input,select")) el.setAttribute("aria-invalid", text ? "true" : "false");
  }
  function show(step) {
    steps.concat("step-back").forEach(function (s) { $(s).hidden = s !== step; });
    var at = step === "step-back" ? steps.length - 1 : steps.indexOf(step);
    document.querySelectorAll(".demo-progress li").forEach(function (li, i) {
      li.classList.toggle("is-done", i < at);
      if (i === at) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
    });
    var first = $(step).querySelector("input,h2");
    if (first && step !== "step-start") { if (first.tagName === "H2") first.tabIndex = -1; first.focus(); }
  }
  function until(ms) { return new Date(ms).toLocaleString([], { weekday: "long", day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" }); }

  function call(path, body, raw) {
    var headers = {};
    if (body) headers["Content-Type"] = "application/json";
    if (session) headers.Authorization = "Bearer " + session.token;
    return fetch(API + path, { method: body ? "POST" : "GET", headers: headers, body: body ? JSON.stringify(body) : undefined, keepalive: path === "/v1/view" }).catch(function () {
      throw { message: "The demo service could not be reached. Please check your connection and try again." };
    }).then(function (r) {
      if (r.ok) return raw ? r.text() : r.json();
      return r.json().catch(function () { return {}; }).then(function (d) {
        throw { status: r.status, message: d.error || "Something went wrong. Please try again.", field: d.field };
      });
    });
  }

  /** Run a form's request with its button locked, and put an error beside its field. */
  function onSubmit(form, fields, work) {
    var button = form.querySelector("[type=submit]");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (button.disabled) return;
      say(""); Object.keys(fields).forEach(function (f) { fieldError(f, ""); });
      var missing = Object.keys(fields).filter(function (f) { return !$(f).value.trim(); });
      missing.forEach(function (f) { fieldError(f, fields[f]); });
      if (missing.length) { $(missing[0]).focus(); return; }
      button.disabled = true;
      work().catch(function (err) {
        var f = err.field === "code" ? Object.keys(fields)[0] : err.field;
        if (f && $(f + "-error")) { fieldError(f, err.message); var el = $(f).matches("fieldset") ? $(f).querySelector("input") : $(f); el.focus(); }
        else { say(err.message, true); status.scrollIntoView({ block: "nearest" }); }
      }).then(function () { button.disabled = false; });
    });
  }

  /* --- Captcha ------------------------------------------------------------ */
  window.kognisCaptcha = function () {
    widget = window.turnstile.render("#captcha", {
      sitekey: root.dataset.sitekey,
      action: "demo-signup", // the demo service accepts only this name
      theme: document.documentElement.getAttribute("data-theme") || "auto",
      callback: function (t) { captcha = t; fieldError("captcha", ""); },
      "expired-callback": function () { captcha = ""; },
      "error-callback": function () { captcha = ""; fieldError("captcha", "The robot check could not load. Please turn off your ad blocker for this page and reload it."); return true; }
    });
  };
  function newCaptcha() { captcha = ""; if (widget !== null) window.turnstile.reset(widget); }
  function loadCaptcha() {
    var s = document.createElement("script");
    s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=kognisCaptcha";
    s.onerror = function () { fieldError("captcha", "The robot check could not load. Please turn off your ad blocker for this page and reload it."); };
    document.head.appendChild(s);
  }

  /* --- Sign-up ------------------------------------------------------------ */
  function boxes() { return Array.from($("products").querySelectorAll("input")); }
  $("products").addEventListener("change", function () { fieldError("products", ""); });
  function chosen() { return only ? [only] : boxes().filter(function (b) { return b.checked; }).map(function (b) { return b.value; }); }
  function onlyFor(id) {
    var box = boxes().find(function (b) { return b.value === id; });
    if (!box) return;
    only = id;
    var name = box.parentNode.textContent.trim();
    $("products").hidden = true; $("demo-only").hidden = false;
    $("only-name").textContent = $("demo-title").textContent = name;
    document.querySelectorAll("[data-about]").forEach(function (s) { s.hidden = s.dataset.about !== id; });
  }
  onSubmit($("step-start"), { name: "Please enter your full name.", company: "Please enter your company name.", email: "Please enter your company email.", phone: "Please enter your phone number." }, function () {
    fieldError("captcha", ""); fieldError("products", "");
    if (!chosen().length) return Promise.reject({ field: "products", message: "Please choose at least one demo." });
    if (!$("country").value) return Promise.reject({ field: "phone", message: "Please choose the country code." });
    if (!captcha) return Promise.reject({ field: "captcha", message: "Please complete the check that you are not a robot." });
    return call("/v1/start", {
      products: chosen(), name: $("name").value, company: $("company").value, email: $("email").value,
      country: $("country").value, phone: $("phone").value, contact: $("contact").checked, captcha: captcha
    }).then(function (d) {
      signupId = d.id;
      $("email-code-hint").textContent = "We sent 6 digits to " + $("email").value.trim() + ".";
      show("step-email");
    }).finally(newCaptcha);
  });
  onSubmit($("step-email"), { "email-code": "Please enter the 6 digits." }, function () {
    return call("/v1/email", { id: signupId, code: $("email-code").value.trim() }).then(function (d) {
      if (d.username) return ready(d);
      $("phone-code-hint").textContent = "We sent 6 digits to the number ending in " + $("phone").value.replace(/\D/g, "").slice(-3) + ".";
      show("step-phone");
    });
  });
  function ready(d) {
    login = d;
    $("made-user").textContent = d.username;
    $("made-pass").textContent = d.password;
    $("made-until").textContent = until(d.expires);
    $("made-mail").textContent = d.emailed ? "We emailed your personal demo link to " + $("email").value.trim() + ". Open it any time in the next 24 hours."
      : "We could not email your personal demo link just now. Your demo login below works all the same, so please copy it.";
    show("step-login");
  }
  if ($("step-phone")) onSubmit($("step-phone"), { "phone-code": "Please enter the 6 digits." }, function () {
    return call("/v1/phone", { id: signupId, code: $("phone-code").value.trim() }).then(ready);
  });
  document.querySelectorAll("[data-resend]").forEach(function (b) {
    b.addEventListener("click", function () {
      b.disabled = true;
      call("/v1/resend", { id: signupId }).then(function () { say("A new code is on its way."); }, function (e) { say(e.message, true); })
        .then(function () { setTimeout(function () { b.disabled = false; }, 5000); });
    });
  });
  $("copy-login").addEventListener("click", function () {
    window.kognisCopy("Kognis demo: https://getkognis.com/demo.html\nDemo user: " + login.username + "\nDemo password: " + login.password + "\nWorks until: " + until(login.expires), function (ok) {
      $("copy-login").textContent = ok ? "Copied" : "Copying is blocked here";
    });
  });

  /* --- Demo login --------------------------------------------------------- */
  function signIn(user, pass) {
    return call("/v1/login", { username: user, password: pass }).then(function (d) { keep(d); return open(has(only) ? only : d.demos[0].id); });
  }
  function has(id) { return session.demos.some(function (d) { return d.id === id; }); }
  function keep(d) {
    session = d;
    try { sessionStorage.setItem("kognis-demo", d.token); } catch (e) { /* works until the page is closed */ }
    $("back-until").textContent = until(d.expires);
    ["back-demos", "stage-demos"].forEach(function (box) {
      $(box).replaceChildren.apply($(box), d.demos.map(function (x) {
        var b = document.createElement("button");
        b.type = "button"; b.className = "btn btn--secondary"; b.dataset.demo = x.id; b.textContent = x.name;
        b.addEventListener("click", function () { open(x.id).catch(function (e) { say(e.message, true); }); });
        return b;
      }));
    });
    show("step-back");
  }
  function ended(message) {
    session = null;
    try { sessionStorage.removeItem("kognis-demo"); } catch (e) { /* nothing kept */ }
    closeStage(); show("step-start"); say(message, true);
  }
  $("open-demo").addEventListener("click", function () {
    var b = this; b.disabled = true;
    signIn(login.username, login.password).catch(function (e) { say(e.message, true); }).then(function () { b.disabled = false; });
  });
  onSubmit($("sign-in"), { username: "Please enter the demo user.", password: "Please enter the demo password." }, function () {
    return signIn($("username").value.trim(), $("password").value.trim()).then(function () { $("password").value = ""; });
  });

  /* --- The demo ----------------------------------------------------------- */
  var frame = null, product = "", view = null, clock = null, before = null;

  function open(id) {
    return call("/v1/demo/" + id, null, true).then(function (html) {
      leave();
      product = id;
      frame = document.createElement("iframe");
      frame.title = "Kognis product demo";
      // No allow-same-origin: the demo cannot read this page, its sign-in or its storage.
      frame.setAttribute("sandbox", "allow-scripts allow-popups allow-popups-to-escape-sandbox");
      var url = URL.createObjectURL(new Blob([html], { type: "text/html;charset=utf-8" }));
      frame.addEventListener("load", function () { URL.revokeObjectURL(url); }, { once: true });
      frame.src = url;
      $("stage-view").replaceChildren(frame);
      $("stage-demos").querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.demo === id)); });
      if ($("demo-stage").hidden) before = document.activeElement;
      $("demo-stage").hidden = false;
      document.documentElement.classList.add("demo-open");
      $("stage-close").focus();
      tick(); clearInterval(clock); clock = setInterval(tick, 1000);
      say("");
    }, function (e) { if (e.status === 401) ended(e.message); throw e; });
  }
  function closeStage() {
    leave(); clearInterval(clock); frame = null;
    $("stage-view").replaceChildren(); $("demo-stage").hidden = true;
    document.documentElement.classList.remove("demo-open");
    if (before && before.isConnected) before.focus();
    before = null;
  }
  $("stage-close").addEventListener("click", closeStage);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !$("demo-stage").hidden) closeStage(); });

  /** Once a second: add to the time on this page while it is visible, and end the demo on time. */
  function tick() {
    if (!session) return;
    var left = session.expires - Date.now();
    if (left <= 0) { ended("Your 24 hours are over and the demo login is destroyed. You can sign up again."); return; }
    var h = Math.floor(left / 3600000), m = Math.floor(left % 3600000 / 60000);
    $("stage-left").textContent = (h ? h + " h " : "") + m + " min left";
    if (view && document.visibilityState === "visible") { view.seconds++; if (view.seconds % 30 === 0) report(); }
  }
  function report() {
    if (!view || !session) return;
    call("/v1/view", view).catch(function (e) { if (e.status === 401) ended(e.message); });
  }
  function leave() { report(); view = null; }
  function newId() { return Array.from(crypto.getRandomValues(new Uint8Array(8)), function (b) { return b.toString(16).padStart(2, "0"); }).join(""); }

  window.addEventListener("message", function (e) {
    if (!frame || e.source !== frame.contentWindow || !e.data || !e.data.kognisDemo) return;
    if (e.data.kognisDemo === "click") { if (view) view.clicks++; return; }
    var page = String(e.data.page).slice(0, 60);
    if (view && view.page === page) return;
    leave();
    view = { id: newId(), product: product, page: page, title: String(e.data.title).slice(0, 60), seconds: 0, clicks: 0 };
    report();
  });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") report(); });

  /* --- The personal link from the email: demo.html#open-<product>-<key> ----- */
  function openLink() {
    var m = /^#open-([a-z]+)-(\w+)$/.exec(location.hash);
    if (!m) return false;
    // Take the key out of the address bar, so that it is not shared or shown by accident.
    history.replaceState(null, "", location.pathname);
    say("Opening your demo.");
    session = null;
    call("/v1/link", { key: m[2] }).then(function (d) { keep(d); return open(has(m[1]) ? m[1] : d.demos[0].id); })
      .catch(function (e) { if (e.status === 401) ended(e.message); else say(e.message, true); });
    return true;
  }
  window.addEventListener("hashchange", openLink);

  /* --- Start -------------------------------------------------------------- */
  onlyFor(new URLSearchParams(location.search).get("product"));
  var region = (navigator.language || "").split("-")[1];
  if (region && $("country").querySelector('option[value="' + CSS.escape(region) + '"]')) $("country").value = region;
  loadCaptcha();
  var saved = null;
  try { saved = sessionStorage.getItem("kognis-demo"); } catch (e) { /* no storage */ }
  if (!openLink() && saved) {
    session = { token: saved };
    call("/v1/session").then(function (d) {
      d.token = saved; session = d;
      // Signed in, but for other products: this page then asks for a sign-up for the new one.
      if (only && !has(only)) session = null; else keep(d);
    }, function () {
      session = null;
      try { sessionStorage.removeItem("kognis-demo"); } catch (e) { /* nothing kept */ }
    });
  }
})();
