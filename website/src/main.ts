import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";

interface Trial { d: number; ratio: number; n: number; seed: number; err_naive: number; err_ustat: number; aniso_perp: number }
interface Cell { n: number; n_seeds: number; median_diff: number; ci95: [number, number]; median_err_naive: number; median_err_ustat: number }

const PREFS_KEY = "study-119-prefs";
const PRIMARY = "d30_r8";
const CELL_ORDER = ["d30_r8", "d20_r8", "d10_r8", "d30_r4", "d20_r4", "d10_r4"];
const SVG = "http://www.w3.org/2000/svg";

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;

const f3 = (x: number) => x.toFixed(3);
const cellKey = (t: Trial) => `d${t.d}_r${t.ratio}`;
const cellLabel = (key: string, cell: Cell) => {
  const [d, r] = key.slice(1).split("_r");
  return `d = ${d}, n / d^1.5 = ${r}, n = ${cell.n}`;
};

function el<K extends keyof SVGElementTagNameMap>(name: K, attrs: Record<string, string | number>): SVGElementTagNameMap[K] {
  const node = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  return node;
}

function gauge(t: Trial, title: string): SVGSVGElement {
  const R = 150, ox = 24, oy = 174;
  const svg = el("svg", { viewBox: "0 0 210 196", role: "img", class: "gauge" });
  const label = el("title", {});
  label.textContent = title;
  svg.append(label);
  for (const frac of [0.25, 0.5, 0.75, 1]) {
    svg.append(el("path", { d: `M ${ox + R * frac} ${oy} A ${R * frac} ${R * frac} 0 0 0 ${ox} ${oy - R * frac}`, class: frac === 1 ? "arc" : "arc faint" }));
  }
  for (let deg = 0; deg <= 90; deg += 15) {
    const a = (deg * Math.PI) / 180;
    svg.append(el("line", { x1: ox + (R - 6) * Math.cos(a), y1: oy - (R - 6) * Math.sin(a), x2: ox + R * Math.cos(a), y2: oy - R * Math.sin(a), class: "tick" }));
  }
  svg.append(el("line", { x1: ox, y1: oy, x2: ox + R + 8, y2: oy, class: "base" }));
  svg.append(el("line", { x1: ox, y1: oy, x2: ox, y2: oy - R - 8, class: "base" }));
  const an = Math.asin(Math.min(1, t.err_naive)), au = Math.asin(Math.min(1, t.err_ustat));
  const r = R * 0.62;
  svg.append(el("path", { d: `M ${ox} ${oy} L ${ox + r * Math.cos(au)} ${oy - r * Math.sin(au)} A ${r} ${r} 0 0 0 ${ox + r * Math.cos(an)} ${oy - r * Math.sin(an)} Z`, class: "wedge" }));
  svg.append(el("line", { x1: ox, y1: oy, x2: ox + R * Math.cos(an), y2: oy - R * Math.sin(an), class: "ray naive" }));
  svg.append(el("line", { x1: ox, y1: oy, x2: ox + R * Math.cos(au), y2: oy - R * Math.sin(au), class: "ray ustat" }));
  svg.append(el("circle", { cx: ox, cy: oy, r: 4, class: "pivot" }));
  return svg;
}

function legend(t: Trial): HTMLElement {
  const ul = document.createElement("ul");
  ul.className = "legend";
  ul.innerHTML = `<li><span class="key naive" aria-hidden="true"></span>Naive Phi Phi^T: <span class="fig">${f3(t.err_naive)}</span></li>` +
    `<li><span class="key ustat" aria-hidden="true"></span>U-statistic: <span class="fig">${f3(t.err_ustat)}</span></li>`;
  return ul;
}

function strip(trials: Trial[], cell: Cell, selected: number, compare: number): SVGSVGElement {
  const W = 640, H = 120, pad = 40;
  const diffs = trials.map((t) => t.err_naive - t.err_ustat);
  const lo = Math.min(0, ...diffs, cell.ci95[0]), hi = Math.max(...diffs, cell.ci95[1]);
  const span = hi - lo || 1;
  const x = (v: number) => pad + ((v - lo) / span) * (W - 2 * pad);
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", class: "strip", width: W, height: H });
  const label = el("title", {});
  label.textContent = `Naive error minus U-statistic error for ${trials.length} seeds; median ${f3(cell.median_diff)}, 95% CI ${f3(cell.ci95[0])} to ${f3(cell.ci95[1])}`;
  svg.append(label);
  svg.append(el("rect", { x: x(cell.ci95[0]), y: 30, width: Math.max(1, x(cell.ci95[1]) - x(cell.ci95[0])), height: 44, class: "ci" }));
  svg.append(el("line", { x1: x(0), y1: 18, x2: x(0), y2: 86, class: "zero" }));
  svg.append(el("line", { x1: x(cell.median_diff), y1: 24, x2: x(cell.median_diff), y2: 80, class: "median" }));
  const sorted = trials.map((t, i) => ({ t, d: diffs[i] })).sort((a, b) => a.d - b.d);
  sorted.forEach(({ t, d }, i) => {
    const y = 40 + (i % 4) * 8;
    if (t.seed === compare && compare !== selected) svg.append(el("rect", { x: x(d) - 5, y: y - 5, width: 10, height: 10, class: "dot compare" }));
    else svg.append(el("circle", { cx: x(d), cy: y, r: t.seed === selected ? 6 : 3.5, class: t.seed === selected ? "dot selected" : "dot" }));
  });
  const text = (v: string, xx: number, cls = "axis") => { const n = el("text", { x: xx, y: 106, class: cls, "text-anchor": "middle" }); n.textContent = v; svg.append(n); };
  text("0", x(0));
  text(`median ${f3(cell.median_diff)}`, Math.min(W - pad, Math.max(pad + 30, x(cell.median_diff))), "axis strong");
  if (lo < 0) text(f3(lo), pad, "axis");
  text(f3(hi), W - pad, "axis");
  return svg;
}

function render(data: StudyData): void {
  const cells = data.cells as Record<string, Cell>;
  const trials = data.trials as Trial[];
  const byCell = new Map<string, Trial[]>();
  for (const t of trials) byCell.set(cellKey(t), [...(byCell.get(cellKey(t)) ?? []), t]);

  const leadSeed = byCell.get(PRIMARY)![0];
  const lead = document.querySelector<HTMLElement>("#lead-gauge")!;
  lead.replaceChildren(gauge(leadSeed, `Angle gauge for seed ${leadSeed.seed}`), legend(leadSeed));
  document.querySelector("#lead-caption")!.textContent =
    `Saved example: seed ${leadSeed.seed} at d = 30, n = ${leadSeed.n}. Each ray sits at the largest angle between the recovered and true subspaces; the U-statistic ray (solid) is closer to the baseline.`;

  const prefs = readPrefs(PREFS_KEY, { cell: PRIMARY, seed: leadSeed.seed, compare: byCell.get(PRIMARY)![1].seed });
  let cellId = cells[prefs.cell] ? prefs.cell : PRIMARY;
  const seedsOf = () => byCell.get(cellId)!;
  let seed = seedsOf().some((t) => t.seed === prefs.seed) ? prefs.seed : seedsOf()[0].seed;
  let compare = seedsOf().some((t) => t.seed === prefs.compare) ? prefs.compare : seedsOf()[1].seed;

  const cellSel = document.querySelector<HTMLSelectElement>("#cell")!;
  cellSel.replaceChildren(...CELL_ORDER.map((k) => new Option(cellLabel(k, cells[k]) + (k === PRIMARY ? " (primary)" : ""), k)));
  const compareSel = document.querySelector<HTMLSelectElement>("#compare")!;
  const seedsBox = document.querySelector<HTMLElement>("#seeds")!;

  let playing = false;
  const playback = new Playback(seedsOf().length, 700, (i) => { seed = seedsOf()[i].seed; update(); }, (s) => {
    playing = s === "playing";
    document.querySelector("#playstate")!.textContent = s;
    document.querySelector("#play")!.textContent = s === "playing" ? "Pause" : "Step through seeds";
  });
  const playBtn = document.querySelector<HTMLButtonElement>("#play")!;
  playBtn.addEventListener("click", () => {
    if (playing) { playback.pause(); playing = false; return; }
    playing = true;
    playback.jump(seedsOf().findIndex((t) => t.seed === seed));
    playback.play();
  });
  document.addEventListener("visibilitychange", () => { if (document.hidden) playing = false; });
  const applyMotion = () => {
    playBtn.hidden = reducedMotion.matches;
    document.querySelector<HTMLElement>("#motion-note")!.hidden = !reducedMotion.matches;
  };
  reducedMotion.addEventListener("change", applyMotion);
  applyMotion();

  function fillSeeds(): void {
    seedsBox.replaceChildren(...seedsOf().map((t) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seed";
      b.dataset.seed = String(t.seed);
      b.textContent = String(t.seed);
      b.addEventListener("click", () => { playback.pause(); playing = false; seed = t.seed; update(); });
      return b;
    }));
    compareSel.replaceChildren(...seedsOf().map((t) => new Option(`seed ${t.seed}`, String(t.seed))));
  }

  function update(): void {
    const list = seedsOf();
    const cell = cells[cellId];
    const t = list.find((x) => x.seed === seed)!;
    const c = list.find((x) => x.seed === compare)!;
    cellSel.value = cellId;
    compareSel.value = String(compare);
    seedsBox.querySelectorAll<HTMLButtonElement>("button").forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.seed) === seed)));
    document.querySelector("#setting-h")!.textContent = `Setting: ${cellLabel(cellId, cell)}, ${list.length} seeds`;
    document.querySelector("#bench-gauge")!.replaceChildren(gauge(t, `Angle gauge for seed ${t.seed}`), legend(t));
    const diff = t.err_naive - t.err_ustat, cdiff = c.err_naive - c.err_ustat;
    document.querySelector("#sheet")!.innerHTML =
      `<div><dt>Seed</dt><dd class="fig" id="result">${t.seed}</dd></div>` +
      `<div><dt>Naive minus U-statistic</dt><dd class="fig" id="diff">${f3(diff)}</dd></div>` +
      `<div><dt>Off-subspace diagonal term</dt><dd class="fig">${t.aniso_perp.toFixed(4)}</dd></div>` +
      `<div><dt>Setting median difference</dt><dd class="fig">${f3(cell.median_diff)} [${f3(cell.ci95[0])}, ${f3(cell.ci95[1])}]</dd></div>`;
    const word = diff > cdiff ? "larger" : diff < cdiff ? "smaller" : "the same";
    document.querySelector("#compare-line")!.textContent = c.seed === t.seed
      ? "Pick a different seed to compare."
      : `Seed ${c.seed}: difference ${f3(cdiff)}, so seed ${t.seed}'s gap is ${word} by ${f3(Math.abs(diff - cdiff))}.`;
    document.querySelector("#strip-caption")!.textContent =
      `Naive error minus U-statistic error, one dot per seed (${list.length} seeds) at ${cellLabel(cellId, cell)}. Shaded band: 95% CI of the median; ring: selected seed; square: compare seed.`;
    document.querySelector("#strip")!.replaceChildren(strip(list, cell, seed, compare));
    writePrefs(PREFS_KEY, { cell: cellId, seed, compare });
  }

  cellSel.addEventListener("change", () => {
    playback.pause(); playing = false;
    cellId = cellSel.value;
    seed = seedsOf()[0].seed;
    compare = seedsOf()[1].seed;
    fillSeeds();
    update();
  });
  compareSel.addEventListener("change", () => { compare = Number(compareSel.value); update(); });
  document.querySelector("#export")!.addEventListener("click", () => {
    const list = seedsOf();
    const pick = (s: number) => { const x = list.find((y) => y.seed === s)!; return { ...x }; };
    const claimIds = cellId === PRIMARY ? ["C1", "C3", "C5"] : cellId.endsWith("_r8") ? ["C6"] : ["C7"];
    downloadJson(`study-119-${cellId}-seed-${seed}.json`, {
      setting: cellId,
      cell: cells[cellId],
      selected: pick(seed),
      compare: pick(compare),
      trials_sha256: data.trials_sha256,
    }, data, claimIds);
  });

  fillSeeds();
  update();
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  status.hidden = false;
  errorBox.hidden = true;
  try {
    const data = await loadData();
    if (!data.cells || !Array.isArray(data.trials)) throw new Error("unexpected data shape");
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
