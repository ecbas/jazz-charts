/* Sticky metronome bar for every song page.
   Include with: <script src="/metronome.js" data-bpm="120" defer></script>
   It sits right under the page header, stays in view while scrolling, and is hidden when printing. */
(function () {
  var me = document.currentScript;
  var DEF = parseInt((me && me.getAttribute("data-bpm")) || "120", 10) || 120;
  var KEY = "metro:" + location.pathname;
  var MIN = 40, MAX = 220;

  function load() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify({ bpm: bpm, only24: only24 })); } catch (e) {} }
  var st = load();
  var bpm = clamp(st.bpm || DEF), only24 = !!st.only24;
  function clamp(v) { return Math.max(MIN, Math.min(MAX, Math.round(v))); }

  var css = document.createElement("style");
  css.textContent = [
    ".metro{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;",
    "background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-family:var(--body);color:var(--ink)}",
    ".metro button{font:inherit;font-size:.85rem;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:6px;height:32px;padding:0 10px;cursor:pointer}",
    ".metro button:hover{border-color:var(--accent)}",
    ".metro button:focus-visible,.metro input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}",
    ".metro .mplay{width:40px;height:40px;border-radius:50%;padding:0;font-size:1rem;background:var(--accent);color:var(--paper);border-color:var(--accent)}",
    ".metro .mstep{width:32px;padding:0}",
    ".metro input[type=range]{flex:1 1 140px;min-width:100px;accent-color:var(--accent)}",
    ".metro .mbpm{font-weight:600;min-width:4.6em;white-space:nowrap}",
    ".metro .mdots{display:flex;gap:6px}",
    ".metro .mdot{width:14px;height:14px;border-radius:50%;border:1.5px solid var(--line)}",
    ".metro .mdot.on{background:var(--accent);border-color:var(--accent)}",
    ".metro .mdot.hat.on{background:var(--third);border-color:var(--third)}",
    ".metro button[aria-pressed=true]{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}",
    ".metro .mlbl{font-size:.75rem;color:var(--muted);font-weight:600;letter-spacing:.04em;text-transform:uppercase}",
    "@media (max-width:560px){.metro .mlbl{display:none}.metro{gap:8px}}",
    "@media print{.metro{display:none!important}}"
  ].join("");
  document.head.appendChild(css);

  var bar = document.createElement("div");
  bar.className = "metro no-print";
  bar.setAttribute("role", "group");
  bar.setAttribute("aria-label", "Metronome");
  bar.innerHTML =
    '<button type="button" class="mplay" aria-label="Start metronome">▶</button>' +
    '<span class="mlbl">Metronome</span>' +
    '<button type="button" class="mstep" data-d="-4" aria-label="Slower">−</button>' +
    '<input type="range" min="' + MIN + '" max="' + MAX + '" step="1" aria-label="Tempo in beats per minute">' +
    '<button type="button" class="mstep" data-d="4" aria-label="Faster">+</button>' +
    '<span class="mbpm"><span class="mval"></span> bpm</span>' +
    '<span class="mdots" aria-hidden="true"><i class="mdot"></i><i class="mdot hat"></i><i class="mdot"></i><i class="mdot hat"></i></span>' +
    '<button type="button" class="m24" aria-pressed="false" title="Click only on beats 2 and 4, like a hi-hat">Click on 2 and 4</button>' +
    '<button type="button" class="mtap" title="Tap 4 times at the speed you want">Tap</button>';

  var hdr = document.querySelector("header.top");
  if (hdr && hdr.parentNode) hdr.parentNode.insertBefore(bar, hdr.nextSibling);
  else document.body.insertBefore(bar, document.body.firstChild);

  var playB = bar.querySelector(".mplay"), range = bar.querySelector("input"), val = bar.querySelector(".mval"),
      b24 = bar.querySelector(".m24"), tapB = bar.querySelector(".mtap"), dots = bar.querySelectorAll(".mdot");

  function show() { range.value = bpm; val.textContent = bpm; b24.setAttribute("aria-pressed", only24 ? "true" : "false"); }
  function setBpm(v) { bpm = clamp(v); show(); save(); if (running) redo(); }
  // Clicks are booked up to a second ahead; on a tempo or 2-and-4 change, drop the booked ones and rebook.
  function redo() {
    var now = ctx.currentTime, keep = [], cut = null;
    queue.forEach(function (q) {
      if (q[0] > now + 0.05) { if (!cut) cut = q; if (q[2]) q[2].disconnect(); }
      else keep.push(q);
    });
    if (cut) { beat -= queue.length - keep.length; next = cut[0]; }
    queue = keep; schedule();
  }
  show();

  var ctx = null, timer = null, running = false, beat = 0, next = 0, queue = [];
  function click(t, accent) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.frequency.value = accent ? 1500 : 1000;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(accent ? 0.6 : 0.35, t + 0.002);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.05);
    o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t + 0.06);
    return g;
  }
  function schedule() {
    // Schedule clicks well ahead so the page redrawing (e.g. changing a shape) can't make them late.
    var now = ctx.currentTime, ahead = document.hidden ? 1.5 : 1.0;
    // If the page was busy for longer than that, skip the missed beats instead of playing them all at once.
    while (next < now - 0.02) { next += 60 / bpm; beat++; }
    while (next < now + ahead) {
      var b = beat % 4;
      var g = null;
      if (only24) { if (b % 2 === 1) g = click(next, false); }
      else g = click(next, b === 0);
      queue.push([next, b, g]);
      next += 60 / bpm; beat++;
    }
  }
  function paint(b) { for (var i = 0; i < 4; i++) dots[i].classList.toggle("on", i === b); }
  function frame() {
    if (!running) return;
    while (queue.length && queue[0][0] <= ctx.currentTime) paint(queue.shift()[1]);
    requestAnimationFrame(frame);
  }
  function start() {
    if (!ctx) { var AC = window.AudioContext || window.webkitAudioContext; if (!AC) return; ctx = new AC(); }
    ctx.resume();
    running = true; beat = 0; queue = []; next = ctx.currentTime + 0.08;
    timer = setInterval(schedule, 25); schedule(); frame();
    playB.textContent = "❚❚"; playB.setAttribute("aria-label", "Stop metronome");
  }
  function stop() {
    running = false; clearInterval(timer); queue = []; paint(-1);
    playB.textContent = "▶"; playB.setAttribute("aria-label", "Start metronome");
  }

  playB.addEventListener("click", function () { running ? stop() : start(); });
  range.addEventListener("input", function () { setBpm(+range.value); });
  bar.querySelectorAll(".mstep").forEach(function (b) { b.addEventListener("click", function () { setBpm(bpm + +b.getAttribute("data-d")); }); });
  b24.addEventListener("click", function () { only24 = !only24; show(); save(); if (running) redo(); });
  var taps = [];
  tapB.addEventListener("click", function () {
    var t = performance.now();
    taps = taps.filter(function (x) { return t - x < 2500; }); taps.push(t);
    if (taps.length > 1) setBpm(60000 * (taps.length - 1) / (t - taps[0]));
  });
  // Space bar starts/stops, unless you're typing in a box.
  document.addEventListener("keydown", function (e) {
    if (e.code !== "Space" || e.repeat) return;
    var el = e.target, tag = el && el.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || tag === "BUTTON" || (el && el.isContentEditable)) return;
    e.preventDefault(); running ? stop() : start();
  });
})();
