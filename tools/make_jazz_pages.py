"""Build the Doxy, F-blues and My Baby Just Cares For Me guitar pages from the Smack Dab page (same engine).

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
    "mybaby": dict(
        title="My Baby Just Cares For Me Voicings", h1="My Baby Just Cares For Me", prefix="mbcfm",
        sub="Walter Donaldson · 32 bars (A B C D) · medium swing · Use ‹ › in any bar to flip through shapes",
        home=("A", 9), home_key="A", key_note="  (chart key)",
        chords='''  "Amaj7":  ["A", 9, "maj7", [["shell6", 5], ["bE", 5], ["shell5", 12], ["barreA", 12], ["droot", 7]]],
  "Bm7":    ["B", 11, "m7", [["shell5", 2], ["barreA", 2], ["shell6", 7], ["bE", 7], ["droot", 9]]],
  "E7":     ["E", 4, "7", [["shell5", 7], ["barreA", 7], ["shell6", 12], ["bE", 12], ["droot", 2]]],
  "G#m7b5": ["G", 8, "m7b5", [["shell6", 4], ["shell5", 11], ["droot", 6], ["barreA", 11]]],
  "C#7":    ["C", 1, "7", [["shell5", 4], ["barreA", 4], ["shell6", 9], ["bE", 9], ["droot", 11]]],
  "F#m7":   ["F", 6, "m7", [["shell6", 2], ["bE", 2], ["shell5", 9], ["barreA", 9], ["droot", 4]]],
  "B7":     ["B", 11, "7", [["shell5", 2], ["barreA", 2], ["shell6", 7], ["bE", 7], ["droot", 9]]],
  "Dmaj7":  ["D", 2, "maj7", [["shell5", 5], ["barreA", 5], ["shell6", 10], ["bE", 10], ["droot", 0]]],
  "E7/G#":  ["E", 4, "7/3", [["shell6", 0], ["droot", 2], ["bE", 0]]],
  "G7":     ["G", 7, "7", [["shell6", 3], ["bE", 3], ["shell5", 10], ["barreA", 10], ["droot", 5]]],
  "F#7":    ["F", 6, "7", [["shell6", 2], ["bE", 2], ["shell5", 9], ["barreA", 9], ["droot", 4]]],
  "A6":     ["A", 9, "6", [["shell5", 12], ["barreA", 12], ["shell6", 5], ["bE", 5], ["droot", 7]]]''',
        bars_a='["Amaj7", ["Bm7", "E7"], "Amaj7", ["Bm7", "E7"], "Amaj7", ["Bm7", "E7"], "Bm7", "E7", "G#m7b5", {k: "C#7", s: "7♭9"}, "F#m7", "F#m7", "B7", "B7", "Bm7", "E7"]',
        bars_b='["Amaj7", ["Bm7", "E7"], "Amaj7", ["Bm7", "E7"], "Amaj7", ["Bm7", "E7"], "Dmaj7", "Dmaj7", "Dmaj7", "E7/G#", ["Amaj7", "G7"], "F#7", "Bm7", "E7", "A6", "A6"]',
        head_a="A and B <small>(bars 1–16)</small>", head_b="C and D <small>(bars 17–32)</small>",
        rows='[["A", A_BARS.slice(0, 4)], ["", A_BARS.slice(4, 8)], ["B", A_BARS.slice(8, 12)], ["", A_BARS.slice(12)], ["C", B_BARS.slice(0, 4)], ["", B_BARS.slice(4, 8)], ["D", B_BARS.slice(8, 12)], ["", B_BARS.slice(12)]]',
        rows4='[[["A", "B"], A_BARS], [["C", "D"], B_BARS]]',
        blues=("A", 9),
        scale='[[0, "1"], [2, "2"], [4, "3"], [7, "5"], [9, "6"]]', box_off=-1, hi="3", letters="[0, 1, 2, 4, 5]",
        scale_title='`${bl} major pentatonic: ${bluesNotes()} (orange = the 3rd, a good note to land on)`',
        cheat_scale='`${bluesRoot().name} major pentatonic: ${bluesNotes()}. Square = root, orange = 3rd.`',
        card3_h="3. Road map",
        rules="""          <li>Time first. Steady and simple beats busy.</li>
          <li>Shells (3 strings) stay out of the singer's way.</li>
          <li>Play less while the melody is going; fill the gaps between phrases.</li>""",
        note_a='`A (bars 1–8) rocks between ${N("Amaj7")} and ${N("Bm7")} ${N("E7")}, 2 beats each. B (bars 9–16) is the bridge: ${N("G#m7b5")} → ${N("C#7", "7♭9")} → ${N("F#m7")} for 2 bars, ${N("B7")} for 2 bars, then ${N("Bm7")} → ${N("E7")} back home. For ${N("C#7", "7♭9")}, play ${N("C#7")}. Changing a shape in one bar changes every bar with that chord, unless you tick “Just this bar” under it.`',
        note_b='`C (bars 17–24) starts like A, then lands on ${N("Dmaj7")} for 2 bars. D (bars 25–32): ${N("Dmaj7")} | ${N("E7/G#")} | ${N("Amaj7")} ${N("G7")} | ${N("F#7")} | ${N("Bm7")} | ${N("E7")} | ${N("A6")} for 2 bars. ${N("E7/G#")} is ${N("E7")} with its 3rd in the bass, so the bass lands on ${noteName("G", 8)}, a half step under the ${N("Amaj7", "")} that comes next.`',
        refmap='''`<li><b>A (1–8):</b> ${N("Amaj7")} | ${N("Bm7")} ${N("E7")}, three times, then ${N("Bm7")} | ${N("E7")}</li>` +
    `<li><b>B (9–16):</b> ${N("G#m7b5")} | ${N("C#7", "7♭9")} | ${N("F#m7")} ×2 | ${N("B7")} ×2 | ${N("Bm7")} | ${N("E7")}</li>` +
    `<li><b>C (17–24):</b> like A, then ${N("Dmaj7")} ×2</li>` +
    `<li><b>D (25–32):</b> ${N("Dmaj7")} | ${N("E7/G#")} | ${N("Amaj7")} ${N("G7")} | ${N("F#7")} | ${N("Bm7")} | ${N("E7")} | ${N("A6")} ×2</li>`''',
        roadmap='''`<li>Medium swing. Start the metronome around 120 and count off "1, 2, 1-2-3-4".</li>` +
    `<li>Form: A B C D, 8 bars each (32 bars). C starts just like A.</li>` +
    `<li>Watch for the turn in D: ${N("Amaj7")} ${N("G7")} → ${N("F#7")} → ${N("Bm7")} ${N("E7")}.</li>` +
    `<li>Last time through, end on ${N("A6")} and let it ring.</li>`''',
        foot='`<span><b>Form:</b> A B C D, 8 bars each. Two chords in a bar = 2 beats each. ${N("C#7", "7♭9")} → play ${N("C#7")}. End on ${N("A6")}.</span><span><b>Solo:</b> ${keyName()} major pentatonic.</span>`',
        cheat_title='`Walter Donaldson · Key of ${keyName()} · 32 bars · medium swing`',
        solo_tips='''`<li>The ${bl} major pentatonic fits the A and C sections and the ending.</li>` +
    `<li>On the bridge, play less and land on chord roots (${N("F#m7", "")}, ${N("B7", "")}).</li>` +
    `<li>Short phrases, then rest. Leave room for the singer.</li>`''',
        home_desc='<span>32 bars (A B C D) · medium swing · key of A · comping + pentatonic solo</span>',
        presets='{"A|shells": {"Bm7": "7x77xx", "E7": "x767xx"}}',
        core_patch=[
            ('  m6: ["1", "b3", "5", "6"], "7": ["1", "3", "5", "b7"], m7b5: ["1", "b3", "b5", "b7"]\n};',
             '  m6: ["1", "b3", "5", "6"], "7": ["1", "3", "5", "b7"], m7b5: ["1", "b3", "b5", "b7"],\n  "7/3": ["1", "3", "5", "b7"] // 7th chord with its 3rd in the bass (E7/G♯)\n};'),
            ('maj: "", dim7: "°7"};', 'maj: "", dim7: "°7", "7/3": "7"};'),
            ('    maj: [0, 2, 2, 1, null, null], dim7: [0, null, -1, 0, -1, null],\n    maj7: [0, null, 1, 1, null, null],',
             '    maj: [0, 2, 2, 1, null, null], dim7: [0, null, -1, 0, -1, null], "7/3": [4, null, 2, 4, 3, null],\n    maj7: [0, null, 1, 1, null, null],'),
            ('    maj: [null, null, 0, 2, 3, 2], dim7: [null, null, 0, 1, 0, 1],',
             '    maj: [null, null, 0, 2, 3, 2], dim7: [null, null, 0, 1, 0, 1], "7/3": [null, null, 4, 5, 3, 5],'),
            ('    maj: [0, 2, 2, 1, 0, 0], dim7: [0, null, -1, 0, -1, null],\n    maj7: [0, 2, 1, 1, 0, 0],',
             '    maj: [0, 2, 2, 1, 0, 0], dim7: [0, null, -1, 0, -1, null], "7/3": [4, null, 2, 4, 3, 0],\n    maj7: [0, 2, 1, 1, 0, 0],'),
            ('function nameOf(k, suf) { const [letter, pc, q] = CHORDS[k]; return noteName(letter, pc) + (suf === undefined ? SUF[q] : suf); }',
             'function nameOf(k, suf) {\n  const [letter, pc, q] = CHORDS[k];\n  if (q === "7/3" && suf === undefined) return noteName(letter, pc) + "7/" + noteName(LET[(LET.indexOf(letter) + 2) % 7], (pc + 4) % 12);\n  return noteName(letter, pc) + (suf === undefined ? SUF[q] : suf);\n}'),
            ('row.appendChild(h("div", "lab" + (r ? " blank" : ""), label));',
             'row.appendChild(Array.isArray(label) ? h("div", "lab", label[r / per] || "") : h("div", "lab" + (r ? " blank" : ""), label));'),
            ('"aria-label": `${r.name} blues scale, frets', '"aria-label": `${r.name} major pentatonic, frets'),
        ],
    ),
}

DEF = dict(
    card3_h="3. Audition road map",
    rules="""          <li>Time first. Steady and simple beats busy.</li>
          <li>Shells (3 strings) stay out of the way.</li>
          <li>Stay quiet enough to hear the bass and drums.</li>""",
    scale='[[0, "1"], [3, "b3"], [5, "4"], [6, "b5"], [7, "5"], [10, "b7"]]',
    box_off=0, hi="b5", letters="[0, 2, 3, 3, 4, 6]",
    scale_title='`${bl} blues scale: ${bluesNotes()} (orange = the "blue note")`',
    cheat_scale='`${bluesRoot().name} blues scale: ${bluesNotes()}. Square = root, orange = blue note (b5).`',
)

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
        <h3>__CARD3_H__</h3>
        <ol id="roadmap"></ol>
        <h3>Three rules</h3>
        <ul>
__RULES__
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
const BLUES = __SCALE__;
function bluesRoot() { return {L: noteName(BLUES_HOME[0], BLUES_HOME[1]).slice(0, 1), name: noteName(BLUES_HOME[0], BLUES_HOME[1]), pc: (BLUES_HOME[1] + semis()) % 12}; }
function bluesBox() {
  const r = bluesRoot(), byIv = new Map(BLUES.map(([s, l]) => [s, l]));
  let lo = (r.pc - 4 + 12) % 12 + __BOX_OFF__; if (lo <= 0) lo += 12;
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
    const col = lab === "1" ? "var(--root)" : lab === "__HI__" ? "var(--third)" : "var(--other)";
    if (lab === "1") el("rect", {x: cx - 7.5, y: cy - 7.5, width: 15, height: 15, rx: 3, fill: col}, svg);
    else el("circle", {cx, cy, r: 7.5, fill: col}, svg);
    el("text", {x: cx, y: cy + 3, "text-anchor": "middle", "font-size": 8.2, "font-weight": 700, fill: "var(--dot-text)", "font-family": "IBM Plex Sans, sans-serif"}, svg, lab);
  }
  return svg;
}
function bluesNotes() {
  const r = bluesRoot(), i = LET.indexOf(r.L);
  const letters = __LETTERS__; // letter steps from the root, one per scale note
  return BLUES.map(([s], j) => { const L = LET[(i + letters[j]) % 7], pc = (r.pc + s) % 12; return L + ACC[(pc - NAT[L] + 12) % 12]; }).join(" ");
}
function renderHowto() {
  beatRow("beatsFour", [["strum", "hit", "1"], ["strum", "hit accent", "2"], ["strum", "hit", "3"], ["strum", "hit accent", "4"]]);
  beatRow("beatsCharleston", [["hit", "hit accent", "1"], ["", "rest", "&"], ["", "rest", "2"], ["hit", "hit", "&"], ["", "rest", "3"], ["", "rest", "&"], ["", "rest", "4"], ["", "rest", "&"]]);
  const bl = bluesRoot().name;
  document.getElementById("bluesName").textContent = __SCALE_TITLE__;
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
    s = s[:a] + HOWTO.replace("__CARD3_H__", c.get("card3_h", DEF["card3_h"])).replace("__RULES__", c.get("rules", DEF["rules"])) + s[b:]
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
  const sp = h("p"); sp.textContent = {c.get('cheat_scale', DEF['cheat_scale'])};
  solo.append(sb, sp); c3.append(solo, csLegend());
  const f3 = h("div", "cs-foot");
  f3.innerHTML = {c['foot']};
  c3.append(f3);

  const c4 = document.getElementById("cs4"); c4.textContent = "";
  c4.append(csTitle({c['cheat_title']}));
  c4.append(csRows({c.get('rows4', '[["A", A_BARS], ["B", B_BARS]]')}, true, false));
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
    js = JS_HOWTO.replace("__SOLO_TIPS__", c["solo_tips"]).replace("__ROADMAP__", c["roadmap"])
    for kk in ["scale", "box_off", "hi", "letters", "scale_title"]:
        js = js.replace("__" + kk.upper() + "__", str(c.get(kk, DEF[kk])))
    s = s[:a] + js + s[b:]
    if c.get("core_patch"):
        for a1, b1 in c["core_patch"]:
            rep(a1, b1)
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
