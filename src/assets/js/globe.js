/* Kognis — home page globe (index.html).
   A turning dotted globe. A threat appears somewhere, travels to the Kognis
   mark, is investigated, and comes back marked ready for a decision.
   No library. Colours come from the theme tokens. Pauses off-screen, and
   draws one still frame when the visitor prefers reduced motion. */
(function () {
  "use strict";
  var box = document.querySelector("[data-globe]");
  if (!box) return;
  var canvas = box.querySelector("canvas");
  var ctx = canvas.getContext && canvas.getContext("2d");
  if (!ctx) return;

  // Land dots as lon,lat pairs, sampled from Natural Earth (public domain).
  var LAND = [
    -87,82,-35,82,-47,79,-80,79,-27,78,-112,78,-60,78,-40,77,65,76,-52,75,-84,75,-32,74,106,74,126,73,-44,73,93,
    73,113,72,-109,72,81,72,-89,72,153,71,68,71,-154,71,121,70,-49,70,88,70,141,70,-81,70,-29,70,109,69,-114,69,
    24,69,-9,69,44,69,-179,69,11,68,-74,68,-21,68,-54,68,-1,67,-171,67,-34,67,-14,66,6,66,-79,66,-26,66,-59,65,-6,
    65,-91,65,47,65,99,65,-123,65,14,65,152,65,-71,64,67,64,-156,64,-18,64,119,64,-103,64,34,64,172,64,-51,64,87,
    64,-136,64,139,64,54,64,107,63,-116,63,22,63,159,63,74,63,-148,63,127,63,-96,63,42,63,179,63,-43,63,94,63,
    -128,63,9,62,147,62,62,62,-161,62,114,62,-108,62,29,62,167,62,82,62,-141,62,134,62,49,62,102,61,-121,61,17,61,
    155,61,70,61,-153,61,122,61,-100,61,37,61,90,61,-133,61,142,60,57,60,110,60,-113,60,25,60,162,60,77,60,130,60,
    45,60,97,60,-125,59,12,59,-73,59,65,59,-158,59,117,59,-105,59,32,59,85,59,-138,59,137,59,52,59,105,58,-118,58,
    -65,58,72,58,125,58,-98,58,40,58,93,58,-130,58,60,57,113,57,-110,57,28,57,80,57,-5,57,133,57,-90,57,48,57,100,
    57,-122,57,15,57,-70,56,68,56,120,56,-102,56,35,56,88,56,55,56,108,56,-115,56,23,56,160,55,-62,55,75,55,128,
    55,-95,55,43,55,95,55,-127,55,-75,55,63,55,116,55,-107,55,31,55,83,54,-2,54,136,54,-87,54,51,54,103,54,-119,
    54,18,54,-67,54,71,54,123,54,-99,54,38,54,91,53,6,53,58,53,111,53,-112,53,26,53,-59,53,78,53,-7,53,131,53,-92,
    53,46,53,98,52,-124,52,13,52,-72,52,66,52,118,52,-104,52,33,52,86,52,1,52,138,52,-84,52,54,52,106,52,-116,52,
    21,51,-64,51,74,51,126,51,-96,51,41,51,94,51,9,51,-76,51,61,51,114,51,-109,51,29,51,81,50,-4,50,134,50,-89,50,
    49,50,101,50,-121,50,16,50,-69,50,69,50,121,50,-101,50,36,50,89,50,4,49,-81,49,56,49,109,49,-114,49,24,49,76,
    49,129,49,-93,49,44,49,97,49,12,49,-73,48,64,48,117,48,-106,48,32,48,-53,48,84,48,-1,48,137,48,-86,48,52,48,
    104,48,-118,48,19,48,-66,48,72,48,124,47,-98,47,39,47,92,47,7,47,-78,47,59,47,112,47,-111,47,27,47,79,47,132,
    47,-91,47,47,47,99,46,-123,46,15,46,-70,46,67,46,120,46,-103,46,35,46,87,46,2,46,-83,46,55,46,107,46,-115,46,
    22,46,-63,45,75,45,127,45,-95,45,42,45,95,45,10,45,-75,45,62,45,115,45,-108,45,82,45,135,44,-88,44,102,44,
    -120,44,17,44,70,44,122,44,-100,44,90,44,5,44,143,44,-80,44,58,44,110,43,-112,43,25,43,78,43,-7,43,130,43,-92,
    43,45,43,98,43,13,43,-72,43,65,43,118,43,-105,43,85,43,0,42,-85,42,53,42,105,42,-117,42,20,42,73,42,125,42,
    -97,42,93,42,-77,42,60,42,113,41,-109,41,28,41,81,41,-4,41,-89,41,48,41,101,41,-122,41,16,41,68,41,121,41,
    -102,41,36,41,88,41,141,40,-82,40,56,40,108,40,-114,40,23,40,76,40,-94,40,43,40,96,40,63,40,116,39,-107,39,31,
    39,83,39,-2,39,-86,39,104,39,-119,39,71,39,-99,39,39,39,91,39,-79,38,59,38,111,38,-111,38,79,38,-6,38,-91,38,
    46,38,99,38,14,38,66,38,119,38,-104,38,34,38,86,37,139,37,-84,37,54,37,106,37,-116,37,74,37,-96,37,42,37,94,
    37,9,37,-76,37,62,37,114,36,-108,36,82,36,-88,36,49,36,102,36,-121,36,69,36,-101,36,37,36,89,36,4,35,-81,35,
    57,35,109,35,-113,35,24,35,77,35,-93,35,44,35,97,35,65,35,117,35,-105,35,85,34,0,34,-85,34,52,34,105,34,-118,
    34,72,34,-98,34,40,34,92,34,7,34,60,34,112,33,-110,33,80,33,-5,33,132,33,-90,33,47,33,100,33,67,33,120,33,
    -103,33,35,33,88,33,3,33,-82,32,55,32,108,32,-115,32,23,32,75,32,-95,32,43,32,95,32,10,32,63,32,115,32,-107,
    32,83,32,-2,31,-87,31,50,31,103,31,70,31,-100,31,38,31,90,31,5,31,58,31,111,31,-112,31,26,31,78,30,-7,30,-92,
    30,46,30,98,30,13,30,66,30,118,30,-104,30,33,30,86,30,1,30,53,30,106,30,21,29,73,29,-97,29,41,29,93,29,8,29,
    61,29,113,29,-109,29,28,29,81,29,-4,29,101,28,16,28,69,28,121,28,-101,28,36,28,89,28,4,28,-81,28,56,28,109,28,
    -114,28,24,28,76,28,-9,28,44,27,96,27,11,27,64,27,116,27,-106,27,31,27,84,27,-1,27,104,27,19,27,71,27,-13,27,
    -98,26,39,26,92,26,7,26,59,26,112,26,27,26,79,26,-6,26,47,26,99,26,14,26,67,26,119,25,-103,25,34,25,87,25,2,
    25,107,25,22,25,74,25,-11,25,42,25,94,25,10,25,115,24,30,24,82,24,-3,24,50,24,102,24,17,24,70,24,-15,24,-100,
    24,90,24,5,24,57,24,110,23,25,23,77,23,-8,23,45,23,97,23,12,23,-105,23,32,23,85,23,0,23,53,23,105,22,20,22,73,
    22,-12,22,40,22,93,22,8,22,28,22,80,22,-5,22,48,22,100,21,15,21,-102,21,35,21,3,21,55,21,23,21,76,21,-9,21,43,
    21,96,20,11,20,-74,20,31,20,83,20,-2,20,51,20,103,20,18,20,-14,20,-99,20,6,19,26,19,78,19,-7,19,46,19,99,19,
    14,19,-71,19,34,19,1,18,54,18,106,18,21,18,74,18,-11,18,-96,18,9,18,29,18,81,18,-4,17,-89,17,49,17,101,17,16,
    17,-16,17,122,17,37,17,4,17,24,17,77,17,-8,16,-93,16,44,16,12,16,32,16,-1,16,-86,16,52,16,104,16,19,16,-13,16,
    39,15,7,15,27,15,80,15,-5,15,-90,15,47,15,100,15,15,15,35,14,2,14,107,14,22,14,75,14,-10,14,10,14,30,14,-2,13,
    -87,13,103,13,18,13,-15,13,38,13,5,13,25,13,78,12,-7,12,13,12,33,12,0,12,-85,12,106,12,21,12,-12,11,126,11,41,
    11,8,11,28,11,-4,11,48,11,16,11,-69,11,36,10,3,10,23,10,-9,10,44,10,11,10,-74,10,31,9,-1,9,19,9,-66,9,39,9,6,
    9,26,9,-6,8,46,8,99,8,14,8,-71,8,34,8,2,8,22,8,-63,8,-11,7,42,7,9,7,-76,7,29,7,-3,7,49,7,17,7,-68,7,37,6,5,6,
    25,6,-60,6,-8,6,45,6,12,6,-73,6,117,6,32,6,20,5,-65,5,40,5,7,5,27,5,-57,5,48,4,15,4,-70,4,35,4,23,4,-62,4,43,
    3,10,3,-75,3,115,3,30,3,-55,3,103,3,18,3,-67,3,38,3,26,2,-59,2,13,2,-72,2,33,2,-52,2,21,1,-64,1,41,1,-76,1,
    114,1,29,1,-56,1,101,0,16,0,-69,0,36,0,24,0,-61,0,11,-1,-74,-1,117,-1,32,-1,-53,-1,104,-1,19,-1,-66,-1,39,-1,
    -46,-1,-78,-2,112,-2,27,-2,-58,-2,14,-2,-71,-2,119,-2,34,-2,-51,-2,140,-2,22,-3,-63,-3,-43,-3,-75,-3,115,-3,
    30,-3,-55,-3,135,-3,102,-4,17,-4,-68,-4,122,-4,37,-4,-48,-4,142,-4,-80,-4,25,-4,-60,-4,-40,-4,13,-5,-72,-5,33,
    -5,-52,-5,138,-5,105,-5,20,-5,-65,-5,-45,-5,145,-6,-77,-6,28,-6,-57,-6,-37,-6,16,-6,-69,-6,36,-6,-49,-6,141,
    -6,108,-7,23,-7,-62,-7,-42,-7,-74,-7,31,-7,-54,-7,18,-8,-67,-8,39,-8,-46,-8,144,-8,-79,-8,111,-8,26,-8,-59,-8,
    -39,-8,14,-9,-71,-9,119,-9,34,-9,-51,-9,21,-9,-64,-9,-44,-9,-76,-9,29,-10,-56,-10,17,-10,-68,-10,37,-10,-48,
    -10,24,-11,162,-11,-61,-11,-41,-11,-73,-11,32,-11,-53,-11,20,-12,-65,-12,40,-12,-45,-12,27,-12,-58,-12,132,
    -12,15,-12,-70,-13,35,-13,-50,-13,22,-13,-62,-13,-42,-13,-75,-14,30,-14,-55,-14,135,-14,18,-14,-67,-14,38,-14,
    -47,-14,143,-14,25,-15,-60,-15,130,-15,-40,-15,13,-15,-72,-15,33,-15,-52,-15,21,-16,-64,-16,126,-16,-44,-16,
    -109,-16,28,-16,-142,-16,-4,-16,-89,-16,-174,-16,-37,-16,101,-17,-122,-17,153,-17,68,-17,121,-17,36,-17,-49,
    -17,141,-17,24,-17,-61,-17,129,-17,-41,-17,31,-18,-54,-18,136,-18,19,-18,-66,-18,124,-18,-46,-18,144,-19,27,
    -19,-58,-19,132,-19,47,-19,14,-19,34,-19,-51,-19,139,-20,22,-20,-63,-20,127,-20,-43,-20,147,-20,29,-20,-56,
    -20,135,-21,17,-21,-68,-21,122,-21,-48,-21,142,-21,25,-21,-60,-21,130,-21,45,-22,117,-22,32,-22,-53,-22,137,
    -22,20,-22,-65,-22,125,-22,-45,-23,145,-23,28,-23,-57,-23,133,-23,15,-23,-70,-23,120,-24,35,-24,-50,-24,140,
    -24,23,-24,-62,-24,128,-24,148,-24,116,-25,31,-25,-54,-25,136,-25,18,-25,-67,-25,123,-25,143,-25,26,-26,-59,
    -26,131,-26,151,-26,118,-26,-51,-26,139,-26,21,-27,-64,-27,126,-27,146,-27,29,-27,-56,-27,134,-27,16,-28,-69,
    -28,121,-28,141,-28,24,-28,-61,-28,129,-29,149,-29,117,-29,32,-29,-53,-29,137,-29,19,-29,-66,-29,124,-30,144,
    -30,27,-30,-58,-30,132,-30,152,-30,-70,-31,120,-31,140,-31,22,-31,-63,-31,127,-31,147,-32,-55,-32,135,-32,-67,
    -32,123,-32,143,-33,25,-33,-60,-33,150,-33,118,-34,138,-34,20,-34,-65,-34,146,-34,-69,-35,173,-35,141,-36,-62,
    -36,148,-36,-66,-37,144,-37,-59,-38,-71,-38,-63,-39,-68,-40,-73,-41,-65,-42,-70,-43,173,-44,168,-45,-72,-47,
    -69,-49,-74,-51
  ];
  // Illustrative only: these are places on a map, not customers.
  var EVENTS = [
    ["Phishing email", 77, 20], ["Stolen password", -1, 52], ["Ransomware", -96, 38],
    ["Odd admin login", 135, -25], ["Data leaving", 10, 50], ["Malware", 103, 2],
    ["Account takeover", -47, -16], ["Exposed key", 37, 0], ["Suspicious script", 139, 36]
  ];
  var RAD = Math.PI / 180, TILT = 16 * RAD, LIFE = 6.4, GAP = 2.1, TURN = 5; // TURN is degrees a second
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var size = 0, spin = -20, active = [], sinceLast = GAP, last = 0, onscreen = true, raf = 0, colors = {};

  function readColors() {
    var s = getComputedStyle(document.documentElement);
    [["dot", "--color-text-subtle"], ["edge", "--color-border-strong"], ["hot", "--color-primary"], ["ok", "--color-success"],
      ["chip", "--color-surface"], ["text", "--color-text-strong"], ["face", "--color-bg-subtle"]].forEach(function (c) {
      colors[c[0]] = s.getPropertyValue(c[1]).trim();
    });
    colors.font = s.getPropertyValue("--font-sans");
  }

  function resize() {
    size = box.clientWidth;
    var ratio = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = canvas.height = Math.round(size * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    draw(); // sizing a canvas clears it, so redraw at once
  }

  // lon/lat to x, y on the disc and depth (above 0 faces the viewer).
  function project(lon, lat) {
    var a = (lon + spin) * RAD, b = lat * RAD, r = size * 0.42;
    var x = Math.cos(b) * Math.sin(a), y = Math.sin(b), z = Math.cos(b) * Math.cos(a);
    return [size / 2 + x * r, size / 2 - (y * Math.cos(TILT) - z * Math.sin(TILT)) * r, y * Math.sin(TILT) + z * Math.cos(TILT)];
  }

  function clamp(v) { return Math.max(0, Math.min(1, v)); }

  // Point on the curved path between a place (t = 0) and the mark (t = 1).
  function along(p, t) {
    var c = size / 2, mx = (p[0] + c) / 2, my = (p[1] + c) / 2 - size * 0.13, u = 1 - t;
    return [u * u * p[0] + 2 * u * t * mx + t * t * c, u * u * p[1] + 2 * u * t * my + t * t * c];
  }

  function disc(x, y, r, fill, alpha) {
    ctx.globalAlpha = alpha;
    ctx.fillStyle = fill;
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
    ctx.globalAlpha = 1;
  }

  function path(p, from, to, color, alpha) {
    if (to <= from) return;
    ctx.globalAlpha = alpha; ctx.strokeStyle = color; ctx.lineWidth = 2; ctx.lineCap = "round";
    ctx.beginPath();
    for (var i = 0; i <= 24; i++) {
      var q = along(p, from + (to - from) * i / 24);
      if (i) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]);
    }
    ctx.stroke(); ctx.globalAlpha = 1;
  }

  function chip(p, side, title, state, color, alpha) {
    var fs = size < 400 ? 12 : 13;
    ctx.font = "600 " + fs + "px " + colors.font;
    var w1 = ctx.measureText(title).width;
    ctx.font = "500 " + fs + "px " + colors.font;
    var w = Math.max(w1, ctx.measureText(state).width) + 22, h = fs * 2 + 22;
    // Sit on the outer side of the point, and always inside the picture.
    var x = side < 0 ? p[0] - w - 12 : p[0] + 12;
    var y = p[1] < size / 2 ? p[1] - h - 4 : p[1] + 4;
    x = Math.max(1, Math.min(size - w - 1, x));
    y = Math.max(1, Math.min(size - h - 1, y));
    // Never cover the mark: slide the label above or below it.
    var c = size / 2, m = size * 0.095;
    if (x < c + m && x + w > c - m && y < c + m && y + h > c - m) y = p[1] < c ? c - m - h : c + m;
    ctx.globalAlpha = alpha;
    ctx.fillStyle = colors.chip; ctx.strokeStyle = color; ctx.lineWidth = 1.25;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x, y, w, h, 9); else ctx.rect(x, y, w, h);
    ctx.fill(); ctx.stroke();
    ctx.textBaseline = "top";
    ctx.fillStyle = colors.text; ctx.font = "600 " + fs + "px " + colors.font; ctx.fillText(title, x + 11, y + 8);
    ctx.fillStyle = color; ctx.font = "500 " + fs + "px " + colors.font; ctx.fillText(state, x + 11, y + 12 + fs);
    ctx.globalAlpha = 1;
  }

  function draw() {
    var c = size / 2, i;
    ctx.clearRect(0, 0, size, size);
    disc(c, c, size * 0.42, colors.face, 1);
    ctx.strokeStyle = colors.edge; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(c, c, size * 0.42, 0, 7); ctx.stroke();

    var dot = Math.max(1, size / 330);
    ctx.fillStyle = colors.dot;
    for (i = 0; i < LAND.length; i += 2) {
      var q = project(LAND[i], LAND[i + 1]);
      if (q[2] <= 0) continue;
      ctx.globalAlpha = 0.18 + 0.62 * q[2];
      ctx.beginPath(); ctx.arc(q[0], q[1], dot, 0, 7); ctx.fill();
    }
    ctx.globalAlpha = 1;

    var pulse = 0;
    active.forEach(function (e) {
      var p = project(e.lon, e.lat), t = e.age, fade = clamp(t / 0.3) * clamp((LIFE - t) / 0.6);
      var done = t > 3.6, color = done ? colors.ok : colors.hot;
      var ring = (t % 1.2) / 1.2;
      if (!done) {
        ctx.globalAlpha = (1 - ring) * 0.6 * fade; ctx.strokeStyle = color; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(p[0], p[1], 5 + ring * size * 0.05, 0, 7); ctx.stroke(); ctx.globalAlpha = 1;
      }
      path(p, clamp((t - 1.5) / 0.7), clamp((t - 0.8) / 0.8), colors.hot, fade);
      path(p, 1 - clamp((t - 2.9) / 0.7), 1 - clamp((t - 3.5) / 0.7), colors.ok, fade);
      disc(p[0], p[1], Math.max(4, size / 95), color, fade);
      if (t > 1.5 && t < 3.1) pulse = Math.max(pulse, Math.sin((t - 1.5) / 1.6 * Math.PI));
      e.chip = [p, e.side, e.name, done ? "Ready for your decision" : t > 1.5 ? "Kognis is investigating" : "Threat spotted", color, fade];
    });
    if (pulse) disc(c, c, size * (0.09 + 0.05 * pulse), colors.hot, 0.22 * pulse);
    active.forEach(function (e) { chip.apply(null, e.chip); });
  }

  // Where a label's middle will be, some seconds from now.
  function labelAt(e, later) {
    var p = project(e.lon + later * TURN, e.lat);
    return [p[0] + e.side * 95, p[1]];
  }

  // Next place that faces the viewer for its whole life, is clear of the mark
  // in the middle, and whose label never meets one already showing.
  function spawn() {
    var c = size / 2;
    for (var n = 0; n < EVENTS.length; n++) {
      var d = EVENTS.shift();
      EVENTS.push(d);
      var p = project(d[1], d[2]), end = project(d[1] + LIFE * TURN, d[2]);
      // The label keeps one side, chosen by where the place spends its time.
      var e = { name: d[0], lon: d[1], lat: d[2], age: 0, side: p[0] + end[0] < size ? -1 : 1 };
      var clear = active.every(function (o) {
        return [0, (LIFE - o.age) / 2, LIFE - o.age].every(function (t) {
          var a = labelAt(e, t), b = labelAt(o, t);
          return Math.abs(a[0] - b[0]) > 185 || Math.abs(a[1] - b[1]) > 75;
        });
      });
      if (clear && p[2] > 0.2 && end[2] > 0.25 && Math.hypot(p[0] - c, p[1] - c) > size * 0.13) {
        active.push(e);
        return true;
      }
    }
    return false;
  }

  function frame(now) {
    var dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    spin += dt * TURN;
    active.forEach(function (e) { e.age += dt; });
    active = active.filter(function (e) { return e.age < LIFE; });
    sinceLast += dt;
    if (sinceLast > GAP && active.length < 2 && spawn()) sinceLast = 0;
    draw();
    raf = onscreen ? requestAnimationFrame(frame) : 0;
  }

  function play() {
    if (still || raf || !onscreen) return;
    last = performance.now();
    raf = requestAnimationFrame(frame);
  }

  readColors();
  if (still) active = [{ name: "Phishing email", lon: 77, lat: 20, age: 4.6, side: 1 }];
  resize();
  if ("ResizeObserver" in window) new ResizeObserver(resize).observe(box);
  else window.addEventListener("resize", resize);

  function recolor() { readColors(); if (!raf) draw(); }
  new MutationObserver(recolor).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  if (window.matchMedia) {
    var dark = window.matchMedia("(prefers-color-scheme: dark)");
    if (dark.addEventListener) dark.addEventListener("change", recolor);
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      onscreen = entries[0].isIntersecting;
      play();
    }).observe(box);
  }
  play();
})();
