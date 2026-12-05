// Contrast check for theme/tokens.css (WCAG 2.2: 4.5:1 text, 3:1 large text and UI parts).
// Reads the oklch() tokens of both themes, converts them to sRGB, and checks every allowed
// pairing in PAIRS. Run: node tools/contrast.mjs  (exits 1 on any failure).
// Ratios are rounded down, so a pair can never round up into a pass.
import { readFileSync } from "node:fs";

const css = readFileSync(new URL("../theme/tokens.css", import.meta.url), "utf8");

function block(selectorStart) {
  const i = css.indexOf(selectorStart);
  if (i < 0) throw new Error(`no block ${selectorStart}`);
  const body = css.slice(css.indexOf("{", i) + 1, css.indexOf("}", i));
  const out = {};
  for (const m of body.matchAll(/--([\w-]+)\s*:\s*oklch\(([^)]*)\)/g)) {
    const [L, C, H] = m[2].trim().split(/\s+/).map(parseFloat);
    out[m[1]] = { L, C, H };
  }
  return out;
}

// OKLCH -> linear sRGB (Björn Ottosson's OKLab matrices)
function toLinear({ L, C, H }) {
  const h = (H * Math.PI) / 180;
  const a = C * Math.cos(h), b = C * Math.sin(h);
  const l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3;
  const m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3;
  const s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3;
  return [
    4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
    -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
    -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s,
  ];
}
const clamp = (x) => Math.min(1, Math.max(0, x));
const gamma = (x) => (x <= 0.0031308 ? 12.92 * x : 1.055 * x ** (1 / 2.4) - 0.055);
const hex = (lin) =>
  "#" + lin.map((x) => Math.round(clamp(gamma(clamp(x))) * 255).toString(16).padStart(2, "0")).join("").toUpperCase();
// Luminance from the 8-bit hex the browser will actually paint
function lum(lin) {
  const h = hex(lin);
  const c = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255)
    .map((v) => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
const ratio = (a, b) => {
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return Math.floor(((x + 0.05) / (y + 0.05)) * 100) / 100;
};

// [foreground, background, minimum]. A new pairing goes here, and must pass, before it's used.
const TEXT = 4.5, UI = 3;
const PAIRS = [];
for (const bg of ["paper", "paper-band", "card"]) { // paper-band: the darkest point of the strata background
  for (const fg of ["ink", "ink-soft", "link", "cherenkov-text", "aurora-text", "gold-text", "bronze-text", "sodium-text"])
    PAIRS.push([fg, bg, TEXT]);
  for (const fg of ["edge", "btn-edge", "focus", "cherenkov", "aurora", "gold", "bronze"]) PAIRS.push([fg, bg, UI]);
}
// The focus ring is drawn with outline-offset, so it sits on --paper or --card, never on a button.
PAIRS.push(["on-btn", "btn-bg", TEXT]);
// The frame (header, footer) is polar night in both themes
PAIRS.push(["frame-ink", "frame-bg", TEXT], ["frame-ink-soft", "frame-bg", TEXT],
  ["frame-accent", "frame-bg", TEXT], ["focus-frame", "frame-bg", UI],
  ["frame-gold", "frame-bg", UI], ["frame-cherenkov", "frame-bg", UI], ["frame-bronze", "frame-bg", UI], ["frame-line", "frame-bg", 1.5]);
// Real or shuffled sky (site/): the real-sky line in --sodium, NGC 1068's dashed line in --aurora
// (both already UI pairs), text over a hovered choice on --card-sunk, and the pressed theme button
PAIRS.push(["sodium", "card", UI]); // only ever on a card: on --paper it is 2.88:1, so never put it there
// A neutrino's journey: key swatches on the dark figure window; ruler dots and the aside edge on cards
PAIRS.push(["frame-gold", "frame-bg", UI], ["frame-cherenkov", "frame-bg", UI], ["frame-ink-soft", "frame-bg", UI], ["cherenkov", "card", UI], ["aurora", "card", UI]);
// The alert desk: Gold and Bronze badge shapes, hexagon fills and edges on cards
PAIRS.push(["gold", "card", UI], ["bronze", "card", UI], ["ink-soft", "card", UI], ["cherenkov", "card-sunk", UI]);
PAIRS.push(["ink", "card-sunk", TEXT], ["ink-soft", "card-sunk", TEXT], ["frame-ink", "frame-bg-2", TEXT],
  ["frame-ink-soft", "frame-bg", UI]);
// One panel per step: "Keep this" and the Step 3 parts sit on --card-sunk inside a --card panel
PAIRS.push(["aurora-text", "card-sunk", TEXT], ["cherenkov-text", "card-sunk", TEXT], ["link", "card-sunk", TEXT],
  ["aurora", "card-sunk", UI], ["edge", "card-sunk", UI]);
// Catching a ghost: sensors, strings, bubbles and ticks on the ice column (--frame-bg-2); depth notes on the figure window;
// the events strip (tracks in --ink, cascades as --cherenkov rings) and the feedback edges on cards
PAIRS.push(["frame-cherenkov", "frame-bg-2", UI], ["frame-ink-soft", "frame-bg-2", UI], ["frame-accent", "frame-bg-2", UI],
  ["frame-accent", "frame-bg", TEXT], ["ink", "card", UI]);
// --frame-line is a faint guide (equator, year ticks), never the only cue: 1.5:1 keeps it quiet but visible

const frame = block(":root {");
const themes = { light: { ...frame, ...block(":root,") }, dark: { ...frame, ...block('[data-theme="dark"]') } };
let failed = 0;
for (const [name, t] of Object.entries(themes)) {
  console.log(`\n${name} theme`);
  const lin = Object.fromEntries(Object.entries(t).map(([k, v]) => [k, toLinear(v)]));
  for (const [k, v] of Object.entries(lin))
    if (v.some((x) => x < -0.001 || x > 1.001)) console.log(`  note: --${k} is outside sRGB; the browser clips it`);
  for (const [fg, bg, min] of PAIRS) {
    if (!lin[fg] || !lin[bg]) { console.log(`  MISSING --${!lin[fg] ? fg : bg}`); failed++; continue; }
    const r = ratio(lin[fg], lin[bg]);
    const ok = r >= min;
    if (!ok) failed++;
    console.log(`  ${ok ? "pass" : "FAIL"}  ${r.toFixed(2)}:1 (needs ${min})  --${fg} ${hex(lin[fg])} on --${bg} ${hex(lin[bg])}`);
  }
}
console.log(failed ? `\n${failed} failing pair(s)` : "\nAll pairs pass in both themes.");
process.exit(failed ? 1 : 0);
