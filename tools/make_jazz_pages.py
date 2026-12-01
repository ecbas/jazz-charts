"""Build the Doxy and F-blues guitar pages from the Smack Dab page (same engine).

Run from the repo root:  python3 tools/make_jazz_pages.py
"""
import re

SRC = "smackdab/index.html"

SONGS = {
    "doxy": dict(
        title="Doxy Voicings", h1="Doxy", prefix="doxy",
        sub="Sonny Rollins · 16 bars · concert key B♭ · ♩ = 120 · Use ‹ › in any bar to flip through shapes",
        home=("B", 10), home_key="Bb", key_note="  (concert key)",
        chords='''  "Bb7":   ["B", 10, "7", [["shell6", 6], ["bE", 6], ["shell5", 1], ["barreA", 1], ["droot", 8]]],
  "Ab7":   ["A", 8, "7", [["shell6", 4], ["bE", 4], ["shell5", 11], ["barreA", 11], ["droot", 6]]],
  "G7":    ["G", 7, "7", [["shell6", 3], ["bE", 3], ["shell5", 10], ["barreA", 10], ["droot", 5]]],
  "C7":    ["C", 0, "7", [["shell5", 3], ["barreA", 3], ["shell6", 8], ["bE", 8], ["droot", 10]]],
  "F7":    ["F", 5, "7", [["shell6", 1], ["bE", 1], ["shell5", 8], ["barreA", 8], ["droot", 3]]],
  "Eb7":   ["E", 3, "7", [["shell5", 6], ["barreA", 6], ["shell6", 11], ["bE", 11], ["droot", 1]]],
  "Edim7": ["E", 4, "dim7", [["shell5", 7], ["droot", 2], ["shell6", 12], ["bE", 12]]]''',
        bars_a='[["Bb7", "Ab7"], "G7", ["C7", "F7"], "Bb7", ["Bb7", "Ab7"], "G7", "C7", "F7"]',
        bars_b='["Bb7", "Bb7", "Eb7", "Edim7", ["Bb7", "Ab7"], "G7", ["C7", "F7"], "Bb7"]',
        head_a="Bars 1–8", head_b="Bars 9–16",
        rows='[["1", A_BARS.slice(0, 4)], ["5", A_BARS.slice(4)], ["9", B_BARS.slice(0, 4)], ["13", B_BARS.slice(4)]]',
        blues=("B", 10),
        note_a='`The two halves of the first 8 bars are almost the same: ${N("Bb7")} ${N("Ab7")} → ${N("G7")} → ${N("C7")} ${N("F7")} → home. Two chords in one bar = 2 beats each. Changing a shape in one bar changes every bar with that chord.`',
        note_b='`Bars 9–12 are the only new part: ${N("Bb7")} for 2 bars, ${N("Eb7")}, then ${N("Edim7")} leading back. Bars 13–16 repeat bars 1–4. Ending (coda): ${N("Bb7")} ${N("G7")} | ${N("C7")} ${N("F7")} | ${N("Bb7")}, hit on beat 1.`',
        refmap='''`<li><b>Bars 1–4:</b> ${N("Bb7")} ${N("Ab7")} | ${N("G7")} | ${N("C7")} ${N("F7")} | ${N("Bb7")}</li>` +
    `<li><b>Bars 5–8:</b> same start, then ${N("C7")} | ${N("F7")}</li>` +
    `<li><b>Bars 9–12:</b> ${N("Bb7")} | ${N("Bb7")} | ${N("Eb7")} | ${N("Edim7")}</li>` +
    `<li><b>Bars 13–16:</b> same as bars 1–4 · Ending: ${N("Bb7")} ${N("G7")} | ${N("C7")} ${N("F7")} | ${N("Bb7")}</li>`''',
        roadmap='''`<li>Count off at ♩ = 120: "1, 2, 1-2-3-4".</li>` +
    `<li>Comp through the 16-bar form, 2–3 times.</li>` +
    `<li>Last time: play the ending, ${N("Bb7")} ${N("G7")} | ${N("C7")} ${N("F7")} | ${N("Bb7")}, and stop on beat 1.</li>` +
    `<li>Listen to the Doxy recording in your audition folder first.</li>`''',
        foot='`<span><b>Form:</b> 16 bars. Two chords in a bar = 2 beats each. Ending: ${N("Bb7")} ${N("G7")} | ${N("C7")} ${N("F7")} | ${N("Bb7")}.</span><span><b>Solo:</b> the ${keyName()} blues scale works over the whole tune.</span>`',
        cheat_title='`Sonny Rollins · Key of ${keyName()} (concert) · 16 bars · ♩ = 120`',
        solo_tips='''`<li>The ${bl} blues scale works over the whole tune.</li>` +
    `<li>Short phrases (3–5 notes), then rest. Space sounds good.</li>` +
    `<li>Land on the 1 at the end of a phrase.</li>`''',
        home_desc='<span>16 bars · concert key B♭ · comping + blues-scale solo</span>',
    ),
    "fblues": dict(
        title="F Blues Voicings", h1="Blues in F", prefix="fblues",
        sub="Jazz blues · 12 bars · ♩ = 120 · Use ‹ › in any bar to flip through shapes",
        home=("F", 5), home_key="F", key_note="  (audition key)",
        chords='''  "F7":    ["F", 5, "7", [["shell6", 1], ["bE", 1], ["shell5", 8], ["barreA", 8], ["droot", 3]]],
  "Bb7":   ["B", 10, "7", [["shell5", 1], ["barreA", 1], ["shell6", 6], ["bE", 6], ["droot", 8]]],
  "Cm7":   ["C", 0, "m7", [["shell5", 3], ["barreA", 3], ["shell6", 8], ["bE", 8], ["droot", 10]]],
  "Bdim7": ["B", 11, "dim7", [["shell5", 2], ["shell6", 7], ["droot", 9], ["bE", 7]]],
  "Am7":   ["A", 9, "m7", [["shell6", 5], ["bE", 5], ["shell5", 12], ["barreA", 12], ["droot", 7]]],
  "D7":    ["D", 2, "7", [["shell5", 5], ["barreA", 5], ["shell6", 10], ["bE", 10], ["droot", 0]]],
  "Gm7":   ["G", 7, "m7", [["shell6", 3], ["bE", 3], ["shell5", 10], ["barreA", 10], ["droot", 5]]],
  "C7":    ["C", 0, "7", [["shell5", 3], ["barreA", 3], ["shell6", 8], ["bE", 8], ["droot", 10]]]''',
        bars_a='["F7", "Bb7", "F7", ["Cm7", "F7"], "Bb7", "Bdim7", "F7", ["Am7", "D7"]]',
        bars_b='["Gm7", "C7", ["F7", "D7"], ["Gm7", "C7"]]',
        head_a="Bars 1–8", head_b="Bars 9–12",
        rows='[["1", A_BARS.slice(0, 4)], ["5", A_BARS.slice(4)], ["9", B_BARS]]',
        blues=("F", 5),
        note_a='`A jazz blues: ${N("F7")} | ${N("Bb7")} | ${N("F7")} | ${N("Cm7")} ${N("F7")} | ${N("Bb7")} | ${N("Bdim7")} | ${N("F7")} | ${N("Am7")} ${N("D7")}. Two chords in one bar = 2 beats each. Changing a shape in one bar changes every bar with that chord.`',
        note_b='`Bars 9–12 are the turnaround: ${N("Gm7")} | ${N("C7")} | ${N("F7")} ${N("D7")} | ${N("Gm7")} ${N("C7")}, which leads back to bar 1. Last time through, end on ${N("F7")}.`',
        refmap='''`<li><b>Bars 1–4:</b> ${N("F7")} | ${N("Bb7")} | ${N("F7")} | ${N("Cm7")} ${N("F7")}</li>` +
    `<li><b>Bars 5–8:</b> ${N("Bb7")} | ${N("Bdim7")} | ${N("F7")} | ${N("Am7")} ${N("D7")}</li>` +
    `<li><b>Bars 9–12:</b> ${N("Gm7")} | ${N("C7")} | ${N("F7")} ${N("D7")} | ${N("Gm7")} ${N("C7")}</li>` +
    `<li>Last time: end on ${N("F7")}</li>`''',
        roadmap='''`<li>Count off at ♩ = 120, or start the play-along track (in your audition folder).</li>` +
    `<li>Comp 1 chorus (12 bars).</li>` +
    `<li>Solo 2–3 choruses.</li>` +
    `<li>Comp 1 more chorus, end on ${N("F7")}.</li>`''',
        foot='`<span><b>Form:</b> 12-bar jazz blues. Two chords in a bar = 2 beats each. Last time, end on ${N("F7")}.</span><span><b>Solo:</b> the ${keyName()} blues scale works over the whole form.</span>`',
        cheat_title='`Jazz blues · Key of ${keyName()} · 12 bars · ♩ = 120`',
        solo_tips='''`<li>The ${bl} blues scale works over the whole form.</li>` +
    `<li>Start simple: a 3-note riff, repeated, then changed a little.</li>` +
    `<li>Leave space. Count where bar 1 is so you don't get lost.</li>`''',
        home_desc='<span>12-bar jazz blues · comping + blues-scale solo · play-along at ♩ = 120</span>',
        presets='{"F|shells": {"Am7": "5x55xx"}}',
    ),
}

HOWTO = '''  <section class="sheet" id="howto">
    <div class="sheet-head"><h2>How to play it</h2></div>
    <div class="how-grid">
      <div class="how-card">
        <h3>1. Comping</h3>
        <p class="how-sub">Start here: four to the bar</p>
        <div class="beats" id="beatsFour"></div>
        <p>A short strum on every beat, a little harder on 2 and 4.</p>
        <p class="how-sub">Then try the Charleston</p>
        <div class="beats eight" id="beatsCharleston"></div>
        <p>Hit on 1 and the "and" of 2, then let it go. Two chords in a bar = 2 beats each.</p>
      </div>
      <div class="how-card">
        <h3>2. Soloing</h3>
        <p class="how-sub" id="bluesName"></p>
        <div class="kb-box" id="bluesBox"></div>
        <ul id="soloTips"></ul>
      </div>
      <div class="how-card">
        <h3>3. Audition road map</h3>
        <ol id="roadmap"></ol>
        <h3>Three rules</h3>
        <ul>
          <li>Time first. Steady and simple beats busy.</li>
          <li>Shells (3 strings) stay out of the way.</li>
          <li>Stay quiet enough to hear the bass and drums.</li>
        </ul>
      </div>
    </div>
  </section>

'''

JS_HOWTO = r'''// ---- How to play it ----
function beatRow(id, beats) {
  const row = document.getElementById(id); row.textContent = "";
  beats.forEach(([label, cls, n]) => { const b = h("div", "beat " + cls); b.append(h("div", "bn", n), h("div", "bc", label)); row.appendChild(b); });
}
// Blues scale (1 b3 4 b5 5 b7), first box with the root on the low E string.
const BLUES = [[0, "1"], [3, "b3"], [5, "4"], [6, "b5"], [7, "5"], [10, "b7"]];
function bluesRoot() { return {L: noteName(BLUES_HOME[0], BLUES_HOME[1]).slice(0, 1), name: noteName(BLUES_HOME[0], BLUES_HOME[1]), pc: (BLUES_HOME[1] + semis()) % 12}; }
function bluesBox() {
  const r = bluesRoot(), byIv = new Map(BLUES.map(([s, l]) => [s, l]));
  let lo = (r.pc - 4 + 12) % 12; if (lo === 0) lo = 12;
  const n = 4, colW = 30, rowH = 17, L = 8, T = 8, W = L + n * colW + 6, H = T + 5 * rowH + 20;
  const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": `${r.name} blues scale, frets ${lo} to ${lo + 3}`});
  const y = s => T + (5 - s) * rowH;
  for (let s = 0; s < 6; s++) el("line", {x1: L, x2: L + n * colW, y1: y(s), y2: y(s), stroke: "var(--muted)", "stroke-width": s === 0 ? 1.4 : 0.9}, svg);
  for (let k = 0; k <= n; k++) el("line", {x1: L + k * colW, x2: L + k * colW, y1: T, y2: T + 5 * rowH, stroke: "var(--muted)", "stroke-width": 0.9}, svg);
  for (let k = 0; k < n; k++) el("text", {x: L + (k + 0.5) * colW, y: T + 5 * rowH + 14, "text-anchor": "middle", "font-size": 9.5, "font-family": "IBM Plex Mono, monospace", fill: "var(--muted)", "font-weight": k === 0 ? 700 : 400}, svg, String(lo + k));
  for (let s = 0; s < 6; s++) for (let k = 0; k < n; k++) {
    const f = lo + k, iv = (OPEN[s] + f - r.pc + 120) % 12, lab = byIv.get(iv);
    if (!lab) continue;
    const cx = L + (k + 0.5) * colW, cy = y(s);
    const col = lab === "1" ? "var(--root)" : lab === "b5" ? "var(--third)" : "var(--other)";
    if (lab === "1") el("rect", {x: cx - 7.5, y: cy - 7.5, width: 15, height: 15, rx: 3, fill: col}, svg);
    else el("circle", {cx, cy, r: 7.5, fill: col}, svg);
    el("text", {x: cx, y: cy + 3, "text-anchor": "middle", "font-size": 8.2, "font-weight": 700, fill: "var(--dot-text)", "font-family": "IBM Plex Sans, sans-serif"}, svg, lab);
  }
  return svg;
}
function bluesNotes() {
  const r = bluesRoot(), i = LET.indexOf(r.L);
  const letters = [0, 2, 3, 3, 4, 6]; // the blue note is spelled as a raised 4th (B♭ blues: E, F blues: B)
  return BLUES.map(([s], j) => { const L = LET[(i + letters[j]) % 7], pc = (r.pc + s) % 12; return L + ACC[(pc - NAT[L] + 12) % 12]; }).join(" ");
}
function renderHowto() {
  beatRow("beatsFour", [["strum", "hit", "1"], ["strum", "hit accent", "2"], ["strum", "hit", "3"], ["strum", "hit accent", "4"]]);
  beatRow("beatsCharleston", [["hit", "hit accent", "1"], ["", "rest", "&"], ["", "rest", "2"], ["hit", "hit", "&"], ["", "rest", "3"], ["", "rest", "&"], ["", "rest", "4"], ["", "rest", "&"]]);
  const bl = bluesRoot().name;
  document.getElementById("bluesName").textContent = `${bl} blues scale: ${bluesNotes()} (orange = the "blue note")`;
  const box = document.getElementById("bluesBox"); box.textContent = ""; box.appendChild(bluesBox());
  document.getElementById("soloTips").innerHTML = __SOLO_TIPS__;
  document.getElementById("roadmap").innerHTML = __ROADMAP__;
}
'''


def build(slug, c):
    s = open(SRC).read()

    def rep(a, b, n=1):
        nonlocal s
        assert s.count(a) == n, (slug, s.count(a), a[:90])
        s = s.replace(a, b)

    rep("<title>Smack Dab Voicings</title>", f"<title>{c['title']}</title>")
    rep("      <h1>Smack Dab in the Middle</h1>", f"      <h1>{c['h1']}</h1>")
    a = s.index('<p class="sub">Key of <span id="keyLabel">'); b = s.index("</p>", a)
    s = s[:a] + f'<p class="sub">Key of <span id="keyLabel"></span> · {c["sub"]}' + s[b:]
    # shells first by default; drop the lyrics box
    rep('let STYLE = "barre"; // barre | shells | mixed', 'let STYLE = "shells"; // barre | shells | mixed')
    rep('''          <option value="barre">Barre chords first (full 6-string shapes)</option>
          <option value="shells">Shells first: bass + D &amp; G strings (steadiest)</option>''',
        '''          <option value="shells">Shells first: bass + D &amp; G strings (best for comping)</option>
          <option value="barre">Barre chords first (full 6-string shapes)</option>''')
    rep('<div class="lyr-tools no-print" id="lyrTools">', '<div class="lyr-tools no-print" id="lyrTools" hidden>')
    # how-to section
    a = s.index('  <section class="sheet" id="howto">'); b = s.index('  <section class="sheet" id="sheetA">')
    s = s[:a] + HOWTO + s[b:]
    rep('<h2>Verse <small>(bars 1–8; same chords for all 4 verses)</small></h2>', f'<h2>{c["head_a"]}</h2>')
    rep('<h2>Chorus <small>(bars 9–16)</small></h2>', f'<h2>{c["head_b"]}</h2>')
    rep('.beats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 4px; }',
        '.beats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 4px; }\n.beats.eight { grid-template-columns: repeat(8, minmax(0, 1fr)); gap: 3px; }\n.beats.eight .beat { min-height: 40px; padding: 3px; }\n.kb-box svg { width: 100%; max-width: 260px; height: auto; display: block; }\n.cs-row.four { grid-template-columns: 1.6em repeat(4, minmax(0, 1fr)); }\n.cs-solo { display: grid; grid-template-columns: 160px 1fr; gap: 12px; align-items: center; }\n.cs-solo svg { width: 100%; height: auto; display: block; }\n.cs-solo p { margin: 0; font-size: 0.72rem; color: var(--muted); }')
    # song data
    a = s.index("// The song, as written in E♭"); b = s.index("const KEYS = [")
    s = s[:a] + f'''// The song in its home key: [letter, root pitch class, quality, shape options in that key].
const HOME = {{letter: "{c['home'][0]}", pc: {c['home'][1]}}};
const BLUES_HOME = ["{c['blues'][0]}", {c['blues'][1]}];
const CHORDS = {{
{c['chords']}
}};
const A_BARS = {c['bars_a']};
const B_BARS = {c['bars_b']};

''' + s[b:]
    rep('let KEY = "Eb";', f'let KEY = "{c["home_key"]}";')
    rep("const PRESETS = {};", f"const PRESETS = {c.get('presets', '{}')};")
    a2 = s.index("const walkText = () =>"); b2 = s.index("\n", a2)
    s = s[:a2] + 'const walkText = () => "";' + s[b2:]
    s = s.replace("smd-", f"{c['prefix']}-")
    rep('left.appendChild(h("h3", "", "Smack Dab in the Middle"));', f'left.appendChild(h("h3", "", "{c["h1"]}"));')
    # csRows: rows of 4 bars (lead-sheet style)
    rep('''    for (let r = 0; r < bars.length; r += 8) {
      const row = h("div", "cs-row" + (withDiagrams ? " tall" : ""));''', '''    const per = bars.length <= 4 || four ? 4 : 8;
    for (let r = 0; r < bars.length; r += per) {
      const row = h("div", "cs-row" + (withDiagrams ? " tall" : "") + (per === 4 ? " four" : ""));''')
    rep("      bars.slice(r, r + 8).forEach((b, j) => {", "      bars.slice(r, r + per).forEach((b, j) => {")
    rep('        const cell = h("div", "cs-bar" + (j === 4 ? " phrase" : ""));', '        const cell = h("div", "cs-bar" + (j === 4 && per === 8 ? " phrase" : ""));')
    rep("function csRows(sections, withDiagrams) {", "function csRows(sections, withDiagrams, four) {")
    # cheat sheets
    a = s.index("function renderCheat() {"); b = s.index('let layout = "3";')
    s = s[:a] + f'''function renderCheat() {{
  lyrSeq = 0;
  const rows = {c['rows']};
  const c3 = document.getElementById("cs3"); c3.textContent = "";
  c3.append(csTitle({c['cheat_title']}));
  c3.append(csRows(rows, false, true));
  c3.append(h("p", "cs-key-h", "Your shapes"));
  const key3 = h("div", "cs-key");
  Object.keys(CHORDS).forEach(k => {{
    const v = voicing(k, pick(k));
    const cell = h("div", "cell");
    cell.append(h("div", "sym", v.disp), diagram(v), h("div", "tab", tabString(v.frets)));
    key3.appendChild(cell);
  }});
  ownCells(key3);
  c3.append(key3);
  c3.append(h("p", "cs-key-h", "Soloing"));
  const solo = h("div", "cs-solo"); const sb = h("div"); sb.appendChild(bluesBox());
  const sp = h("p"); sp.textContent = `${{bluesRoot().name}} blues scale: ${{bluesNotes()}}. Square = root, orange = blue note (b5).`;
  solo.append(sb, sp); c3.append(solo, csLegend());
  const f3 = h("div", "cs-foot");
  f3.innerHTML = {c['foot']};
  c3.append(f3);

  const c4 = document.getElementById("cs4"); c4.textContent = "";
  c4.append(csTitle({c['cheat_title']}));
  c4.append(csRows([["A", A_BARS], ["B", B_BARS]], true, false));
  c4.append(csLegend());
  const f4 = h("div", "cs-foot");
  f4.innerHTML = {c['foot']};
  c4.append(f4);
}}
''' + s[b:]
    # notes and how-to
    a = s.index("const playAs = () =>"); b = s.index("\n", a)
    s = s[:a] + 'const playAs = () => "";' + s[b:]
    a = s.index('  document.getElementById("noteA").textContent'); b = s.index("  const kk = keyObj(), easy =")
    s = s[:a] + f'''  document.getElementById("noteA").textContent = {c['note_a']};
  document.getElementById("noteB").textContent = {c['note_b']};
  document.getElementById("refMap").innerHTML =
    {c['refmap']};
''' + s[b:]
    a = s.index("// ---- How to play it ----"); b = s.index("function renderAll() {")
    s = s[:a] + JS_HOWTO.replace("__SOLO_TIPS__", c["solo_tips"]).replace("__ROADMAP__", c["roadmap"]) + s[b:]
    rep('const HOME_KEY = "Eb";', f'const HOME_KEY = "{c["home_key"]}";')
    rep('''(x.id === HOME_KEY ? "  (Real Book key)" : "")''', f'''(x.id === HOME_KEY ? "{c['key_note']}" : "")''')
    left = [w for w in ["Smack Dab", "Eb6", "Adim7", "walkText()}", "boogie", "Nadia", "smd-"] if w in s]
    assert not left, (slug, left)
    open(f"{slug}/index.html", "w").write(s)
    print("built", slug, len(s))


if __name__ == "__main__":
    import os
    for slug, c in SONGS.items():
        os.makedirs(slug, exist_ok=True)
        build(slug, c)
