"""Add per-bar shape overrides ("Just this bar") to the guitar pages. Idempotent."""
import sys
BLOCK = r'''/* Per-bar overrides: a bar with "Just this bar" ticked keeps its own shape. Stored as {slot: {k, i}}. */
const overKey = () => storeKey() + "-bars";
let over = {};
function loadOver() { try { over = JSON.parse(localStorage.getItem(overKey()) || "{}") || {}; } catch (e) { over = {}; } }
function saveOver() { try { localStorage.setItem(overKey(), JSON.stringify(over)); } catch (e) {} }
const slotOf = (bars, i, j) => bars === A_BARS ? `A${i}.${j}` : bars === B_BARS ? `B${i}.${j}` : null;
const ownAt = (slot, k) => { const o = slot && over[slot]; return !!(o && o.k === k && o.i < optsFor(k).length); };
const pickAt = (slot, k) => ownAt(slot, k) ? over[slot].i : pick(k);
function ownCells(box) {
  Object.keys(over).sort((a, b) => (a[0] === b[0] ? parseFloat(a.slice(1)) - parseFloat(b.slice(1)) : a < b ? -1 : 1)).forEach(slot => {
    const k = over[slot].k; if (!ownAt(slot, k)) return;
    const i = parseInt(slot.slice(1), 10), n = slot[0] === "A" ? i + 1 : A_BARS.length + i + 1;
    const v = voicing(k, over[slot].i), cell = h("div", "cell");
    const sym = h("div", "sym"); sym.innerHTML = `${v.disp} <small>bar ${n}</small>`;
    cell.append(sym, diagram(v), h("div", "tab", tabString(v.frets)));
    box.appendChild(cell);
  });
}
'''
CSS = '''.own { display: flex; gap: 5px; align-items: center; justify-content: center; font-size: 0.72rem; color: var(--muted); cursor: pointer; margin-top: 3px; user-select: none; }
.own input { margin: 0; accent-color: var(--third); cursor: pointer; }
.voice.is-own { outline: 2px dashed var(--third); outline-offset: 3px; border-radius: 6px; }
.voice.is-own .own { color: var(--third); font-weight: 600; }
.cs-key .sym small { font-family: var(--body); font-size: 0.6em; color: var(--muted); }
'''
def patch(path):
    s = open(path).read()
    if "function loadOver()" in s: print("already", path); return
    def r(a, b, n=1):
        nonlocal s
        c = s.count(a); assert c == n, (path, a[:60], c); s = s.replace(a, b)
    lp = 'function loadPicks() { try { picks = JSON.parse(localStorage.getItem(storeKey()) || "{}") || {}; } catch (e) { picks = {}; } }'
    r(lp, BLOCK + lp.replace("picks = {}; } }", "picks = {}; } loadOver(); }"))
    r('''function step(k, dir, focusId) {
  const n = optsFor(k).length;
  picks[k] = (pick(k) + dir + n) % n;
  save(); renderAll();''', '''function step(k, dir, focusId, slot) {
  const n = optsFor(k).length;
  if (ownAt(slot, k)) { over[slot].i = (over[slot].i + dir + n) % n; saveOver(); }
  else { picks[k] = (pick(k) + dir + n) % n; save(); }
  renderAll();''')
    r('function clicker(k, idBase, v) {', 'function clicker(k, idBase, v, slot) {')
    r('prev.addEventListener("click", () => step(k, -1, prev.id));\n  next.addEventListener("click", () => step(k, 1, next.id));\n  box.append(prev, h("span", "pos", `${pick(k) + 1}/${v.n}`), next);',
      'prev.addEventListener("click", () => step(k, -1, prev.id, slot));\n  next.addEventListener("click", () => step(k, 1, next.id, slot));\n  box.append(prev, h("span", "pos", `${pickAt(slot, k) + 1}/${v.n}`), next);')
    r('''function voiceBlock(item, v, idBase) {
  const c = h("div", "voice");
  c.append(h("div", "sym", item.d), diagram(v), h("div", "tab", tabString(v.frets)), clicker(item.k, idBase, v), h("div", "fam", v.famName));
  return c;''', '''function voiceBlock(item, v, idBase, slot) {
  const c = h("div", "voice");
  c.append(h("div", "sym", item.d), diagram(v), h("div", "tab", tabString(v.frets)), clicker(item.k, idBase, v, slot));
  if (slot) {
    const own = ownAt(slot, item.k), lab = h("label", "own no-print"), cb = document.createElement("input");
    cb.type = "checkbox"; cb.id = idBase + "-own"; cb.checked = own;
    cb.addEventListener("change", () => {
      if (cb.checked) over[slot] = {k: item.k, i: pick(item.k)}; else delete over[slot];
      saveOver(); renderAll();
      const f = document.getElementById(cb.id); if (f) f.focus({preventScroll: true});
    });
    lab.title = "Give this bar its own shape. Other bars with this chord won't change.";
    lab.append(cb, document.createTextNode("Just this bar"));
    c.appendChild(lab);
    if (own) c.classList.add("is-own");
  }
  c.appendChild(h("div", "fam", v.famName));
  return c;''')
    r('const vs = items.map(it => voicing(it.k, pick(it.k)));', 'const vs = items.map((it, j) => voicing(it.k, pickAt(slotOf(bars, i, j), it.k)));')
    r('if (vs.length === 1) bar.appendChild(voiceBlock(items[0], vs[0], `${gridId}-${i}-0`));', 'if (vs.length === 1) bar.appendChild(voiceBlock(items[0], vs[0], `${gridId}-${i}-0`, slotOf(bars, i, 0)));')
    r('vs.forEach((v, j) => pair.appendChild(voiceBlock(items[j], v, `${gridId}-${i}-${j}`)));', 'vs.forEach((v, j) => pair.appendChild(voiceBlock(items[j], v, `${gridId}-${i}-${j}`, slotOf(bars, i, j))));')
    r('const v = voicing(items[0].k, pick(items[0].k));\n          cell.append(', 'const v = voicing(items[0].k, pickAt(slotOf(bars, r + j, 0), items[0].k));\n          cell.append(')
    r('items.forEach(it => { const v = voicing(it.k, pick(it.k)); const c = h("div");', 'items.forEach((it, q) => { const v = voicing(it.k, pickAt(slotOf(bars, r + j, q), it.k)); const c = h("div");')
    if "key3.appendChild(cell);\n  });\n" in s:
        r("key3.appendChild(cell);\n  });\n", "key3.appendChild(cell);\n  });\n  ownCells(key3);\n")
    r('document.getElementById("reset").addEventListener("click", () => { picks = {}; save(); renderAll(); });',
      'document.getElementById("reset").addEventListener("click", () => { picks = {}; over = {}; save(); saveOver(); renderAll(); });')
    r("  .no-print, .clicker, .fam { display: none !important; }", "  .no-print, .clicker, .fam, .own { display: none !important; }")
    r(".clicker { display: flex;", CSS + ".clicker { display: flex;")
    s = s.replace("Changing a shape in one bar changes every bar with that chord.", "Changing a shape in one bar changes every bar with that chord, unless you tick “Just this bar” under it.")
    open(path, "w").write(s); print("patched", path)
for p in sys.argv[1:]: patch(p)
