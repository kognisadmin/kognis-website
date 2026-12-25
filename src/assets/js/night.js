/* Kognis — the 3 am test (3am-test.html) and its band on the home page.
   Without JS the whole night reads as a list and the form still works.
   Answers never leave the page unless the visitor emails them. */
(function () {
  "use strict";

  var reduced = window.matchMedia
    && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var COLS = 8, ROWS = 11, SEED = [5, 7];      // the first window they get into
  var SPREAD = [1, 5, 16, 34, 60, COLS * ROWS]; // red windows at each moment
  var START = 23 * 60 + 52;                     // Friday 11:52 pm
  var DAYS = ["Friday", "Saturday", "Sunday", "Monday"];
  var MOMENTS = [0, 48, 204, 278, 353, 3398];   // minutes; same as night_page.py

  /* --- The office block ---------------------------------------------------- */
  function drawScene(box) {
    var W = 34, H = 26, GX = 14, GY = 16, X = 74, Y = 62, order = [], svg = "";
    for (var r = 0; r < ROWS; r++) {
      for (var c = 0; c < COLS; c++) {
        // Nearest first, with a fixed wobble so the spread looks uneven.
        order.push([Math.hypot(c - SEED[0], r - SEED[1]) + ((c * 7 + r * 13) % 5) * 0.32 * (c === SEED[0] && r === SEED[1] ? 0 : 1), c, r]);
      }
    }
    order.sort(function (a, b) { return a[0] - b[0]; });
    order.forEach(function (o, i) {
      svg += '<rect class="night__win" data-rank="' + i + '" x="' + (X + o[1] * (W + GX)) + '" y="' + (Y + o[2] * (H + GY)) +
        '" width="' + W + '" height="' + H + '" rx="2"/>';
    });
    box.innerHTML = '<svg viewBox="0 0 520 560" preserveAspectRatio="xMidYMax meet">' +
      '<path class="night__far" d="M0 560V330h46v-70h40v300zM434 560V214h52v88h34v258z"/>' +
      '<path class="night__block" d="M50 560V36h140V12h60v24h220v524z"/>' + svg + "</svg>";
    return Array.prototype.slice.call(box.querySelectorAll(".night__win"));
  }

  function showSpread(stage, wins, step) {
    stage.setAttribute("data-moment", step);
    wins.forEach(function (w) {
      w.classList.toggle("is-lost", step >= 0 && +w.getAttribute("data-rank") < SPREAD[step]);
    });
  }

  /* --- The clock ----------------------------------------------------------- */
  function clockFor(stage) {
    var day = stage.querySelector("[data-day]"), time = stage.querySelector("[data-time]");
    var now = 0, raf = 0;
    function put(mins) {
      now = mins;
      var t = START + Math.round(mins), h = Math.floor(t / 60) % 24, m = t % 60;
      day.textContent = DAYS[Math.floor(t / 1440)];
      time.textContent = (h % 12 || 12) + ":" + (m < 10 ? "0" : "") + m + (h < 12 ? " am" : " pm");
    }
    return function (mins, jump) {
      cancelAnimationFrame(raf);
      if (jump || reduced) { put(mins); return; }
      var from = now, t0 = performance.now();
      (function run(t) {
        var k = Math.min(1, Math.max(0, (t - t0) / 900));
        put(from + (mins - from) * (1 - Math.pow(1 - k, 3)));
        if (k < 1) raf = requestAnimationFrame(run);
      })(t0);
    };
  }

  function span(mins) {
    var h = Math.floor(mins / 60), m = mins % 60;
    return (h ? h + (h === 1 ? " hour " : " hours ") : "") + m + " minutes";
  }

  /* --- Home page band: the night on a loop --------------------------------- */
  document.querySelectorAll("[data-night-loop]").forEach(function (stage) {
    var wins = drawScene(stage.querySelector("[data-night-scene]"));
    var setClock = clockFor(stage), at = 2, timer = 0;
    showSpread(stage, wins, at);
    setClock(MOMENTS[at], true);
    if (reduced || !("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (entries) {
      clearInterval(timer);
      if (!entries[entries.length - 1].isIntersecting) return;
      timer = setInterval(function () {
        at = (at + 1) % MOMENTS.length;
        showSpread(stage, wins, at);
        setClock(MOMENTS[at], at === 0);
      }, 2400);
    }, { threshold: 0.25 }).observe(stage);
  });

  /* --- The test ------------------------------------------------------------ */
  var stage = document.querySelector("[data-night]");
  if (!stage) return;
  var $ = function (s) { return stage.querySelector(s); };
  var wins = drawScene($("[data-night-scene]"));
  var setClock = clockFor(stage);
  var steps = Array.prototype.slice.call(stage.querySelectorAll("[data-step]"));
  var intro = $("[data-night-intro]"), back = $("[data-night-back]"), result = $("[data-night-result]");
  var message = document.getElementById("nt-message"), filled = "";
  var answers = [];

  stage.classList.add("is-live");
  steps.forEach(function (s, i) {
    s.querySelector(".night__answers").hidden = false;
    var n = document.createElement("p");
    n.className = "night__small";
    n.textContent = "Question " + (i + 1) + " of " + steps.length;
    s.insertBefore(n, s.firstChild);
  });

  function show(i, focus) { // -1 is the intro, steps.length is the result
    intro.hidden = i !== -1;
    steps.forEach(function (s, n) { s.classList.toggle("is-current", n === i); });
    back.hidden = i < 0 || i >= steps.length;
    result.hidden = i !== steps.length;
    if (i === steps.length) finish();
    else { showSpread(stage, wins, i); setClock(i < 0 ? 0 : MOMENTS[i], i < 1); }
    if (focus) {
      var h = i < 0 ? $("[data-night-start]") : i < steps.length ? steps[i].querySelector(".night__event") : $("[data-result-title]");
      h.focus({ preventScroll: true });
      if (stage.getBoundingClientRect().top < 0) stage.scrollIntoView();
    }
  }

  function finish() {
    var hit = answers.indexOf("yes"), end = hit < 0 ? steps.length : hit;
    var when = hit < 0 ? "Monday at 8:30 am" : steps[hit].getAttribute("data-day") + " at " + steps[hit].getAttribute("data-clock");
    var gaps = steps.filter(function (s, i) { return answers[i] !== "yes"; }).map(function (s) { return s.getAttribute("data-gap"); });
    showSpread(stage, wins, end);
    setClock(MOMENTS[end]);

    $("[data-result-title]").textContent = hit === 0 ? "You would know straight away." : "You would find out on " + when + ".";
    $("[data-result-text]").textContent =
      hit === 0 ? (gaps.length ? "That is the best place to catch them. If they slipped past it, these are the gaps they could use next."
                               : "You said yes to all five. When did you last test that on a real weekend?")
      : hit < 0 ? "When your team comes back to locked screens, " + span(MOMENTS[end]) + " after the break-in."
      : "That is " + span(MOMENTS[end]) + " after they got in.";

    var list = $(".night__gaps");
    list.textContent = "";
    gaps.forEach(function (g) {
      var li = document.createElement("li");
      li.textContent = g;
      list.appendChild(li);
    });
    $("[data-result-gaps]").hidden = !gaps.length;

    // Fill the message, but never over something the visitor typed.
    if (message && message.value === filled) {
      filled = "I took the 3 am test. " + (hit === 0 ? "We would know straight away." : "We would find out on " + when + ".") +
        (gaps.length ? "\n\nWe could not say yes to:\n- " + gaps.join("\n- ") : "") +
        "\n\nWhat we use for security today: ";
      message.value = filled;
      message.rows = 9;
    }
  }

  function restart() { answers = []; show(0, true); }
  $("[data-night-start]").addEventListener("click", restart);
  $("[data-night-again]").addEventListener("click", restart);
  back.addEventListener("click", function () { answers.pop(); show(answers.length === 0 && steps[0].classList.contains("is-current") ? -1 : answers.length, true); });
  steps.forEach(function (s, i) {
    s.addEventListener("click", function (e) {
      var b = e.target.closest("[data-answer]");
      if (!b) return;
      answers[i] = b.getAttribute("data-answer");
      show(i + 1, true);
    });
  });

  // Shares the question, never the visitor's result: weak spots are private.
  $("[data-night-share]").addEventListener("click", function () {
    var url = "https://getkognis.com/3am-test.html", status = $("[data-share-status]");
    var text = "If somebody broke in to our systems on a Friday night, what time would we find out? Take the 3 am test.";
    if (navigator.share) { navigator.share({ title: "The 3 am test", text: text, url: url }).catch(function () {}); return; }
    window.kognisCopy(text + " " + url, function (ok) {
      status.textContent = ok ? "Copied. Paste it to a colleague. Your result is not included." : "Send them this link: " + url;
    });
  });

  show(-1);
})();
