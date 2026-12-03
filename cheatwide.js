/* Landscape cheat sheet + full-screen view, shared by the guitar pages.
   Include after the page's own scripts: <script src="/cheatwide.js" defer></script>
   It works on the page's existing "chord grid + shape key" sheet (#cs3):
   - adds a "Landscape" layout: chord grid on the left, shapes on the right, sized to fill one landscape page,
     with the text and diagrams sized automatically so it all fits;
   - prints that layout on one landscape Letter page;
   - adds a "Full screen" view that fits the whole sheet on your screen (computer or sideways phone). */
(function () {
  var cs3 = document.getElementById("cs3"), cs4 = document.getElementById("cs4");
  var lay3 = document.getElementById("lay3"), lay4 = document.getElementById("lay4");
  var tog = lay3 && lay3.parentNode;
  if (!cs3 || !cs4 || !lay3 || !lay4 || !tog) return;

  var IN = 96, PAD = 0.3 * IN, CW = 10.3 * IN, CH = 7.75 * IN; // content box = landscape Letter minus 0.35in margins
  var W0 = CW + 2 * PAD, H0 = CH + 2 * PAD;
  var KEY = "cheat-wide:" + location.pathname;
  var wide = true;
  try { if (localStorage.getItem(KEY) === "0") wide = false; } catch (e) {}

  var css = document.createElement("style");
  css.textContent = [
    ".paper.wide{width:" + W0 + "px;height:" + H0 + "px;padding:" + PAD + "px;display:grid;grid-template-columns:minmax(0,var(--cl,1.3fr)) minmax(0,1fr);",
    "grid-template-rows:auto minmax(0,1fr);column-gap:0.28in;row-gap:8px;margin:0;transform-origin:0 0;--cw-f:1;--kc:4}",
    ".paper.wide>.cs-title{grid-column:1/-1}",
    ".paper.wide .cs-title h3{font-size:2rem}.paper.wide .cs-title span{font-size:.85rem}",
    ".paper.wide>.cs-lines{grid-column:1;grid-row:2;display:flex;flex-direction:column;min-height:0;border-top:1px solid var(--line)}",
    ".paper.wide .cs-row{flex:1 0 auto;grid-template-columns:1.7em repeat(8,minmax(0,1fr))}",
    ".paper.wide .cs-row.four{grid-template-columns:1.7em repeat(4,minmax(0,1fr))}",
    ".paper.wide .cs-lyr{flex:0 0 auto}",
    /* iReal-style grid: bar lines only, chords at the left of the bar, % for a repeated bar, boxed section letters, double bar lines between sections */
    ".paper.wide .cs-lines{border-top:0}",
    ".paper.wide .cs-row{border-bottom:0;padding:3px 0}",
    ".paper.wide .cs-row .lab{font-size:1rem;display:flex;align-items:flex-start;justify-content:center;padding-top:4px}",
    ".paper.wide .cs-row .lab b{background:var(--ink);color:var(--paper);padding:1px 4px;line-height:1.1}",
    ".paper.wide .cs-bar{position:relative;align-content:center;padding:6px 4px 2px 7px;border-left:2px solid var(--ink)}",
    ".paper.wide .cs-bar:last-child{border-right:2px solid var(--ink)}",
    ".paper.wide .cs-row.secstart .cs-bar:first-of-type{border-left:6px double var(--ink)}",
    ".paper.wide .cs-row.secend .cs-bar:last-child{border-right:6px double var(--ink)}",
    ".paper.wide .cs-bar.phrase{border-left-width:2px}",
    ".paper.wide .cs-row.secstart .cs-bar.phrase:first-of-type{border-left-width:6px}",
    ".paper.wide .cs-bar .n{position:absolute;top:1px;right:4px;left:auto;font-size:.58rem}",
    ".paper.wide .cs-bar .sym{font-size:calc(2.1rem * var(--cw-f));line-height:1.1;overflow:hidden;text-align:left;display:flex;align-items:center}",
    ".paper.wide .cs-bar .sym.two{font-size:calc(1.6rem * var(--cw-f))}",
    ".paper.wide .ch{display:inline-flex;align-items:baseline;white-space:nowrap}",
    ".paper.wide .ch .acc{font-size:.62em;align-self:flex-start;margin-top:.05em}",
    ".paper.wide .ch .q{font-size:.6em;margin-left:.04em}",
    ".paper.wide .ch .sl{font-size:.5em;margin-left:.06em;position:relative;top:.3em}",
    ".paper.wide .sym .half{flex:0 0 auto;min-width:50%;padding-right:.25em}",
    ".paper.wide .sym .rep{font-size:.8em;padding-left:28%;font-family:var(--body);font-weight:700}",
    ".paper.wide .cs-bar .alt{font-size:.62rem}",
    ".paper.wide>.cw-side{grid-column:2;grid-row:2;display:flex;flex-direction:column;gap:6px;min-height:0;overflow:hidden}",
    ".paper.wide .cs-key,.paper.wide .cs-key.tight{grid-template-columns:repeat(auto-fit,var(--kw,120px));justify-content:space-evenly;gap:6px 8px}",
    ".paper.wide .cs-lyr.half{grid-template-columns:1.7em minmax(0,1fr)}",
    ".paper.wide .cs-key .sym{font-size:1.2rem}",
    ".paper.wide .cs-key .tab{font-size:.62rem}",
    ".paper.wide .cw-side>.cs-key-h{margin:0}",
    ".paper.wide .cw-side>.cs-key-h~.cs-key-h{margin-top:auto}",
    ".paper.wide .cs-solo{grid-template-columns:150px 1fr}",
    ".paper.wide .cs-solo p{font-size:.78rem}",
    ".paper.wide .cs-foot{font-size:.72rem}",
    ".cw-full{position:fixed;inset:0;z-index:100;background:var(--bg);display:flex;flex-direction:column}",
    ".cw-full[hidden]{display:none}",
    ".cw-bar{display:flex;align-items:center;gap:8px;padding:6px max(10px,env(safe-area-inset-right,0px)) 6px max(10px,env(safe-area-inset-left,0px));padding-top:max(6px,env(safe-area-inset-top,0px))}",
    ".cw-bar .metro{position:static;flex:1 1 auto;padding:4px 8px;min-width:0}",
    ".cw-bar .metro .mfull{display:none}",
    ".cw-bar>button{font:inherit;font-size:.9rem;height:36px;padding:0 12px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);cursor:pointer;flex:0 0 auto}",
    ".cw-bar .cw-hint{font-size:.8rem;color:var(--muted)}",
    "@media (orientation:landscape){.cw-bar .cw-hint{display:none}}",
    "@media (max-height:520px){.cw-bar .metro input[type=range],.cw-bar .metro .mtap,.cw-bar .metro .mlbl{display:none}.cw-bar{padding-top:max(3px,env(safe-area-inset-top,0px));padding-bottom:3px}}",
    ".cw-stage{position:relative;flex:1 1 auto;overflow:hidden;padding-bottom:env(safe-area-inset-bottom,0px)}",
    ".cw-stage .paper{position:absolute;top:0;left:0;box-shadow:none}",
    "body.cw-open{overflow:hidden}",
    ".metro .mfull{white-space:nowrap}",
    "@media print{body.print-cheat .paper.wide{width:" + CW + "px!important;height:" + CH + "px!important;padding:0!important;transform:none!important;margin:0!important}.cw-full{display:none!important}}"
  ].join("");
  document.head.appendChild(css);

  // Layout buttons: Landscape (new) · Portrait (the old "chord grid + shape key") · Diagram in every bar.
  var b5 = document.createElement("button");
  b5.type = "button"; b5.id = "lay5"; b5.textContent = "Landscape (fits a screen)";
  tog.insertBefore(b5, lay3);
  lay3.textContent = "Portrait: grid + shapes";
  var actions = tog.parentNode, printBtn = document.getElementById("printCheat");
  var fullBtn = document.createElement("button");
  fullBtn.type = "button"; fullBtn.id = "cheatFull"; fullBtn.textContent = "Full screen";
  fullBtn.title = "Show the landscape cheat sheet filling your screen";
  actions.insertBefore(fullBtn, printBtn || null);

  function save() { try { localStorage.setItem(KEY, wide ? "1" : "0"); } catch (e) {} }
  function isWide() { return wide && !cs3.hidden; }
  function apply() {
    var on = isWide();
    cs3.classList.toggle("wide", on);
    b5.setAttribute("aria-pressed", String(on));
    lay3.setAttribute("aria-pressed", String(!cs3.hidden && !on));
    if (!on) clearFit();
    layout();
  }
  b5.addEventListener("click", function () { wide = true; save(); if (cs3.hidden) lay3.click(); else apply(); });
  lay3.addEventListener("click", function (e) { if (e.isTrusted) { wide = false; save(); } apply(); });
  lay4.addEventListener("click", function () { apply(); });

  // Keep everything after the chord grid in one right-hand column.
  function wrapSide() {
    if (cs3.querySelector(":scope > .cw-side")) return;
    var lines = cs3.querySelector(":scope > .cs-lines"); if (!lines) return;
    var side = document.createElement("div"); side.className = "cw-side";
    var n = lines.nextSibling, rest = [];
    while (n) { rest.push(n); n = n.nextSibling; }
    rest.forEach(function (x) { side.appendChild(x); });
    cs3.appendChild(side);
  }
  function unwrapSide() {
    var side = cs3.querySelector(":scope > .cw-side"); if (!side) return;
    while (side.firstChild) cs3.insertBefore(side.firstChild, side);
    side.remove();
  }
  // 8-bar rows become two 4-bar rows (with their lyric lines), so the grid reads in 4-bar phrases.
  function splitRows() {
    // Only when there's room: a long sheet with lyrics (April) keeps its 8-bar rows.
    var rows = cs3.querySelectorAll(":scope > .cs-lines > .cs-row:not(.four)").length;
    var four = cs3.querySelectorAll(":scope > .cs-lines > .cs-row.four").length;
    var lyr = cs3.querySelectorAll(":scope > .cs-lines > .cs-lyr").length;
    if (rows && (rows * 2 + four) + lyr * 2 > 26) return;
    cs3.querySelectorAll(":scope > .cs-lines > .cs-row:not(.four)").forEach(function (row) {
      var bars = Array.prototype.filter.call(row.children, function (x) { return x.classList.contains("cs-bar"); });
      if (bars.length <= 4) { row.classList.add("four"); return; }
      var row2 = document.createElement("div"); row2.className = row.className + " four"; row.classList.add("four");
      var lab = document.createElement("div"); lab.className = "lab blank"; row2.appendChild(lab);
      bars.slice(4).forEach(function (b) { b.classList.remove("phrase"); row2.appendChild(b); });
      var lyr = row.nextElementSibling, after = row;
      if (lyr && lyr.classList.contains("cs-lyr")) {
        var ins = lyr.querySelectorAll("input");
        if (ins.length === 2) {
          lyr.classList.add("half");
          var lyr2 = document.createElement("div"); lyr2.className = "cs-lyr half";
          var l2 = document.createElement("div"); l2.className = "lab"; lyr2.append(l2, ins[1]);
          lyr.parentNode.insertBefore(lyr2, lyr.nextSibling);
          after = lyr;
          row.parentNode.insertBefore(row2, lyr2);
          return;
        }
      }
      row.parentNode.insertBefore(row2, after.nextSibling);
    });
  }
  // iReal-style chord names in the grid (spelled out: maj7, m7, m7♭5).
  function chordHTML(t) {
    t = t.trim();
    var m = /^([A-G])([♯♭]?)(.*)$/.exec(t);
    if (!m) return t;
    var rest = m[3].replace(/^-7♭5/, "m7♭5").replace(/^-/, "m"), sl = "";
    var k = rest.indexOf("/");
    if (k >= 0) { sl = rest.slice(k); rest = rest.slice(0, k); }
    return '<span class="ch">' + m[1] + (m[2] ? '<span class="acc">' + m[2] + "</span>" : "") +
      (rest ? '<span class="q">' + rest + "</span>" : "") + (sl ? '<span class="sl">' + sl + "</span>" : "") + "</span>";
  }
  function irealize() {
    var rows = Array.prototype.slice.call(cs3.querySelectorAll(":scope > .cs-lines > .cs-row"));
    rows.forEach(function (row, i) {
      var lab = row.querySelector(".lab");
      var start = i === 0 || (lab && !lab.classList.contains("blank") && lab.textContent.trim() !== "");
      row.classList.toggle("secstart", !!start);
      if (lab && start && !lab.querySelector("b") && lab.textContent.trim()) { var b = document.createElement("b"); b.textContent = lab.textContent.trim(); lab.textContent = ""; lab.appendChild(b); }
    });
    rows.forEach(function (row, i) { row.classList.toggle("secend", i === rows.length - 1 || rows[i + 1].classList.contains("secstart")); });
    // Shape names spelled the same way (C-7 → Cm7).
    cs3.querySelectorAll(".cs-key .sym").forEach(function (x) {
      var t = x.firstChild; if (t && t.nodeType === 3) t.nodeValue = t.nodeValue.replace(/^([A-G][♯♭]?)-/, "$1m");
    });
    var prev = null;
    rows.forEach(function (row) {
      row.querySelectorAll(".cs-bar").forEach(function (bar, j) {
        var sym = bar.querySelector(".sym"); if (!sym) { prev = null; return; }
        var txt = sym.getAttribute("data-t");
        if (txt === null) { txt = sym.textContent; sym.setAttribute("data-t", txt); }
        if (txt.trim() === "N.C.") { prev = txt; return; }
        if (j > 0 && prev !== null && txt === prev && !bar.querySelector(".alt")) sym.innerHTML = '<span class="rep">%</span>';
        else if (sym.classList.contains("two")) sym.innerHTML = txt.split(/\s{2,}/).map(function (c) { return '<span class="half">' + chordHTML(c) + "</span>"; }).join("");
        else sym.innerHTML = chordHTML(txt);
        prev = txt;
      });
    });
  }
  // Make the shape diagrams and chord names as big as the space allows without spilling over.
  function autofit() {
    var side = cs3.querySelector(":scope > .cw-side"), lines = cs3.querySelector(":scope > .cs-lines");
    if (!side || !lines) return;
    var syms = Array.prototype.slice.call(cs3.querySelectorAll(".cs-bar .sym"));
    var ones = syms.filter(function (x) { return !x.classList.contains("two"); });
    var twos = syms.filter(function (x) { return x.classList.contains("two"); });
    syms.forEach(function (x) { x.style.fontSize = ""; });
    var fitsSide = function () { return side.scrollHeight <= side.clientHeight + 1; };
    // Fits if the grid isn't too tall and nearly every chord name fits its bar (the odd long one shrinks on its own).
    var fitsLines = function () {
      if (lines.scrollHeight > lines.clientHeight + 1) return false;
      var over = 0;
      for (var i = 0; i < ones.length; i++) if (ones[i].scrollWidth > ones[i].clientWidth + 1) over++;
      return over <= Math.floor(ones.length * 0.12);
    };
    // Largest shape-diagram width that fits the right column (more columns or fewer, whichever is bigger).
    function bestKw() {
      var w = side.clientWidth, gap = 8, best = 50;
      var kwMax = function (c) { return Math.min(240, Math.floor((w - gap * (c - 1)) / c)); };
      var set = function (kw) { cs3.style.setProperty("--kw", kw + "px"); return fitsSide(); };
      for (var c = 2; c <= 9; c++) {
        var hi = kwMax(c), lo = Math.max(50, kwMax(c + 1) + 1);
        if (hi < 50) break;
        if (set(hi)) { best = hi; break; }
        if (lo <= hi && set(lo)) {
          for (var k = 0; k < 6; k++) { var mid = Math.floor((lo + hi) / 2); if (set(mid)) lo = mid; else hi = mid; }
          best = lo; break;
        }
      }
      cs3.style.setProperty("--kw", best + "px");
      return best;
    }
    // Largest chord-name size (same size in every bar) that fits the grid.
    function bestF() {
      var a = 0.4, b = 2.2;
      for (var j = 0; j < 10; j++) { var m = (a + b) / 2; cs3.style.setProperty("--cw-f", m.toFixed(3)); if (fitsLines()) a = m; else b = m; }
      cs3.style.setProperty("--cw-f", a.toFixed(3));
      return a;
    }
    // Try a few splits between the chord grid and the shapes; keep the one where both read biggest.
    // Big chord names first (Eric's pick), as long as the shape diagrams stay readable (at least ~1 inch wide).
    var best = null, fallback = null;
    ["1.5fr", "1.2fr", "0.95fr"].forEach(function (cl) {
      cs3.style.setProperty("--cl", cl);
      var kw = bestKw(), f = bestF(), c = {cl: cl, kw: kw, f: f, score: Math.min(kw / 125, f / 1.5)};
      if (kw >= 96 && (!best || f > best.f + 0.02 || (Math.abs(f - best.f) <= 0.02 && kw > best.kw))) best = c;
      if (!fallback || c.score > fallback.score) fallback = c;
    });
    best = best || fallback;
    cs3.style.setProperty("--cl", best.cl);
    cs3.style.setProperty("--kw", best.kw + "px");
    cs3.style.setProperty("--cw-f", best.f.toFixed(3));
    // Any chord name still too wide for its bar shrinks on its own.
    syms.forEach(function (s) {
      var fs = parseFloat(getComputedStyle(s).fontSize);
      while (s.scrollWidth > s.clientWidth + 1 && fs > 9) { fs -= 1; s.style.fontSize = fs + "px"; }
    });
  }
  var obs = new MutationObserver(function () { layout(); });
  function layout() {
    obs.disconnect();
    if (isWide() || open) { wrapSide(); splitRows(); irealize(); fit(); }
    else if (cs3.querySelector(":scope > .cw-side")) { unwrapSide(); if (typeof renderCheat === "function") renderCheat(); }
    obs.observe(cs3, {childList: true});
  }

  // Scale the sheet to the space it's shown in (page preview or full screen).
  var open = false, ov = null, stage = null, bar = null, home = null, metroHome = null;
  function clearFit() { ["transform", "width", "height", "marginLeft", "marginRight", "marginBottom", "left", "top"].forEach(function (p) { cs3.style[p] = ""; }); }
  function fit() {
    if (!cs3.classList.contains("wide")) return;
    if (open) {
      var W = stage.clientWidth, H = stage.clientHeight;
      var s = Math.min(H / H0, W / W0), w = W / s, hh = H / s;
      cs3.style.width = w + "px"; cs3.style.height = hh + "px";
      cs3.style.marginLeft = cs3.style.marginRight = cs3.style.marginBottom = "";
      autofit();
      cs3.style.transform = "scale(" + s + ")"; cs3.style.left = "0px"; cs3.style.top = "0px";
    } else {
      cs3.style.width = ""; cs3.style.height = ""; cs3.style.left = ""; cs3.style.top = "";
      autofit();
      var box = cs3.parentNode, avail = box.clientWidth - 24;
      var s2 = Math.min(1, avail / W0);
      cs3.style.transform = s2 < 1 ? "scale(" + s2 + ")" : "";
      cs3.style.marginLeft = Math.max(0, (avail - W0 * s2) / 2) + "px";
      cs3.style.marginRight = (-(W0 * (1 - s2))) + "px";
      cs3.style.marginBottom = (-(H0 * (1 - s2))) + "px";
    }
  }
  var rt = null;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(layout, 80); });

  function build() {
    ov = document.createElement("div"); ov.className = "cw-full"; ov.hidden = true;
    ov.setAttribute("role", "dialog"); ov.setAttribute("aria-label", "Cheat sheet, full screen");
    bar = document.createElement("div"); bar.className = "cw-bar";
    var close = document.createElement("button"); close.type = "button"; close.textContent = "✕ Close";
    close.addEventListener("click", hide);
    var hint = document.createElement("span"); hint.className = "cw-hint"; hint.textContent = "Turn your phone sideways for a bigger sheet.";
    bar.append(close, hint);
    stage = document.createElement("div"); stage.className = "cw-stage";
    ov.append(bar, stage); document.body.appendChild(ov);
  }
  function show() {
    if (!ov) build();
    if (!isWide()) { wide = true; save(); if (cs3.hidden) lay3.click(); else apply(); }
    home = document.createComment("cs3"); cs3.parentNode.insertBefore(home, cs3);
    stage.appendChild(cs3);
    var metro = document.querySelector(".metro");
    if (metro) { metroHome = document.createComment("metro"); metro.parentNode.insertBefore(metroHome, metro); bar.insertBefore(metro, bar.children[1] || null); }
    ov.hidden = false; open = true; document.body.classList.add("cw-open");
    if (ov.requestFullscreen) ov.requestFullscreen().catch(function () {});
    layout();
    requestAnimationFrame(layout);
  }
  function hide() {
    if (!open) return;
    open = false; ov.hidden = true; document.body.classList.remove("cw-open");
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(function () {});
    home.parentNode.insertBefore(cs3, home); home.remove();
    var metro = bar.querySelector(".metro");
    if (metro && metroHome) { metroHome.parentNode.insertBefore(metro, metroHome); metroHome.remove(); }
    clearFit(); layout();
    fullBtn.focus({preventScroll: true});
  }
  fullBtn.addEventListener("click", show);
  document.addEventListener("keydown", function (e) { if (open && e.key === "Escape") hide(); });
  document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && open) hide(); else layout(); });

  // A "Cheat sheet" button in the sticky metronome bar opens the full-screen sheet from anywhere on the page.
  function addMetroButton() {
    var metro = document.querySelector(".metro");
    if (!metro) return false;
    if (metro.querySelector(".mfull")) return true;
    var b = document.createElement("button"); b.type = "button"; b.className = "mfull"; b.textContent = "⛶ Cheat sheet";
    b.title = "Full-screen cheat sheet";
    b.addEventListener("click", show);
    metro.appendChild(b);
    return true;
  }
  if (!addMetroButton()) document.addEventListener("DOMContentLoaded", addMetroButton);
  // Chord names use a web font; size things again once it has loaded.
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { layout(); });

  // Print the landscape layout sideways.
  var pageStyle = document.createElement("style");
  window.addEventListener("beforeprint", function () {
    if (document.body.classList.contains("print-cheat") && isWide()) {
      pageStyle.textContent = "@page{size:letter landscape;margin:0.35in}";
      document.head.appendChild(pageStyle);
    }
  });
  window.addEventListener("afterprint", function () { pageStyle.remove(); });

  apply();
  obs.observe(cs3, {childList: true});
})();
