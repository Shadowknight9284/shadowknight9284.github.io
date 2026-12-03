// Interactive lesson widgets for /learn/ (Notes by Nav pilot). Same formulas as the video library
// (life-os ugc/viz/<component>/compute.py); deterministic where the video is, seeded where it simulates.
(function () {
  "use strict";
  const css = (v, d) => getComputedStyle(document.documentElement).getPropertyValue(v).trim() || d;
  const C = () => ({ text: css("--global-text-color", "#222"), mute: css("--global-text-color-light", "#888"),
    hot: "#e4572e", good: "#3aa655", acc: "#2f80ed" });
  // Python's round(): halves go to the even neighbour, so counts match the videos exactly.
  const pyRound = (x) => { const f = Math.floor(x), d = x - f; return d > 0.5 ? f + 1 : d < 0.5 ? f : (f % 2 === 0 ? f : f + 1); };
  const rng = (seed) => () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const el = (tag, attrs, html) => { const e = document.createElement(tag); Object.assign(e, attrs || {}); if (html != null) e.innerHTML = html; return e; };
  function slider(box, label, min, max, step, value, fmt, on) {
    const row = el("label", { className: "lw-row" });
    const out = el("span", { className: "lw-val" });
    const s = el("input", { type: "range", min, max, step, value });
    const upd = () => { out.textContent = fmt(+s.value); on(); };
    s.addEventListener("input", upd);
    row.append(el("span", { className: "lw-lab" }, label), s, out);
    box.append(row);
    return { get v() { return +s.value; }, init: () => { out.textContent = fmt(+s.value); } };
  }
  function canvas(box, h) {
    const c = el("canvas", { className: "lw-canvas" });
    box.append(c);
    const fit = () => { const st = getComputedStyle(box), d = devicePixelRatio || 1;
      const w = box.clientWidth - parseFloat(st.paddingLeft) - parseFloat(st.paddingRight); c.width = w * d; c.height = h * d;  // content width, not padding
      c.style.width = w + "px"; c.style.height = h + "px"; const g = c.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0); return [g, w, h]; };
    return fit;
  }

  // ---- Bayes: a crowd of 1000 ----
  function bayes(box) {
    const POP = 1000, COLS = 40;
    const ctl = el("div", { className: "lw-ctl" }); box.append(ctl);
    const fit = canvas(box, 280), res = el("p", { className: "lw-res" }); box.append(res);
    let prev, sens, spec;
    const draw = () => {
      const p = Math.min(Math.max(prev.v, 1 / POP), 0.5), se = sens.v, sp = spec.v;
      const sick = Math.max(1, pyRound(POP * p)), tp = pyRound(sick * se), fp = pyRound((POP - sick) * (1 - sp));
      const post = p * se / (p * se + (1 - p) * (1 - sp));
      const r = rng(11), order = [...Array(POP).keys()];
      for (let i = POP - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
      const kind = new Array(POP).fill(0);  // 0 healthy, 1 sick & negative, 2 sick & positive, 3 false positive
      order.slice(0, sick).forEach((d, k) => { kind[d] = k < tp ? 2 : 1; });
      order.slice(sick).slice(0, fp).forEach((d) => { kind[d] = 3; });
      const [g, w] = fit(), col = C(), cell = Math.min(w / COLS, 11), rad = cell * 0.32;
      g.clearRect(0, 0, w, 280);
      for (let i = 0; i < POP; i++) {
        const x = (i % COLS) * cell + cell / 2, y = Math.floor(i / COLS) * cell + cell / 2;
        g.beginPath(); g.arc(x, y, kind[i] >= 2 ? rad * 1.45 : rad, 0, 7);
        g.fillStyle = kind[i] === 0 ? col.mute : kind[i] === 1 ? col.hot : kind[i] === 2 ? col.hot : col.acc;
        g.globalAlpha = kind[i] === 0 ? 0.35 : 1; g.fill();
      }
      g.globalAlpha = 1;
      res.innerHTML = `<b>${sick}</b> of 1000 have it; <b>${tp}</b> of them test positive; <b>${fp}</b> healthy people test positive too.<br>` +
        `If you test positive, the chance you have it is ${tp} / ${tp + fp} ≈ <b>${(100 * post).toFixed(1)}%</b>.`;
    };
    prev = slider(ctl, "prevalence", 0.001, 0.5, 0.001, 0.01, (v) => (100 * v).toFixed(1) + "%", () => draw());
    sens = slider(ctl, "sensitivity", 0.5, 0.9999, 0.0001, 0.99, (v) => (100 * v).toFixed(2) + "%", () => draw());
    spec = slider(ctl, "specificity", 0.5, 0.9999, 0.0001, 0.99, (v) => (100 * v).toFixed(2) + "%", () => draw());
    [prev, sens, spec].forEach((s) => s.init());
    draw(); addEventListener("resize", draw);
  }

  // ---- LLN: running average of coin flips ----
  function lln(box) {
    const ctl = el("div", { className: "lw-ctl" }); box.append(ctl);
    const fit = canvas(box, 260), res = el("p", { className: "lw-res" }); box.append(res);
    let p, n, seed = 3;
    const btn = el("button", { className: "btn btn-sm z-depth-0" }, "new run"); btn.onclick = () => { seed++; draw(); };
    const draw = () => {
      const r = rng(seed), avg = []; let s = 0;
      for (let i = 1; i <= n.v; i++) { s += r() < p.v ? 1 : 0; avg.push(s / i); }
      const [g, w, h] = fit(), col = C(), L = 34, B = 22, X = (i) => L + (w - L - 8) * i / (avg.length - 1), Y = (v) => 8 + (h - B - 8) * (1 - v);
      g.clearRect(0, 0, w, h); g.font = "11px sans-serif"; g.fillStyle = col.mute; g.strokeStyle = col.mute; g.lineWidth = 1;
      [0, 0.25, 0.5, 0.75, 1].forEach((v) => { g.fillText(v.toFixed(2), 2, Y(v) + 4); });
      g.beginPath(); g.moveTo(L, Y(0)); g.lineTo(w - 8, Y(0)); g.stroke();
      g.setLineDash([5, 4]); g.strokeStyle = col.good; g.beginPath(); g.moveTo(L, Y(p.v)); g.lineTo(w - 8, Y(p.v)); g.stroke(); g.setLineDash([]);
      g.strokeStyle = col.acc; g.lineWidth = 2; g.beginPath(); avg.forEach((v, i) => (i ? g.lineTo(X(i), Y(v)) : g.moveTo(X(i), Y(v)))); g.stroke();
      const at = (k) => avg[Math.min(k, avg.length) - 1].toFixed(3);
      res.innerHTML = `After 10 flips: <b>${at(10)}</b> · after 100: <b>${at(100)}</b> · after ${avg.length}: <b>${at(avg.length)}</b> (true p = ${p.v}).`;
    };
    p = slider(ctl, "p", 0.05, 0.95, 0.05, 0.5, (v) => v.toFixed(2), () => draw());
    n = slider(ctl, "flips", 50, 2000, 50, 500, (v) => String(v), () => draw());
    [p, n].forEach((s) => s.init()); ctl.append(btn);
    draw(); addEventListener("resize", draw);
  }

  // ---- CLT: means of n dice ----
  function clt(box) {
    const ctl = el("div", { className: "lw-ctl" }); box.append(ctl);
    const fit = canvas(box, 260), res = el("p", { className: "lw-res" }); box.append(res);
    let n, sides; const SAMPLES = 4000;
    const draw = () => {
      const k = sides.v, mu = (k + 1) / 2, sd1 = Math.sqrt((k * k - 1) / 12), sdn = sd1 / Math.sqrt(n.v);
      const wdt = k <= 10 ? 0.25 : 0.5, lo = 1 - wdt / 2, bins = Math.ceil((k - lo) / wdt) + 1, hist = new Array(bins).fill(0);
      const r = rng(7);
      for (let s = 0; s < SAMPLES; s++) { let t = 0; for (let j = 0; j < n.v; j++) t += 1 + Math.floor(r() * k); hist[Math.floor((t / n.v - lo) / wdt)]++; }
      const dens = hist.map((c) => c / (SAMPLES * wdt)), peak = 1 / (Math.sqrt(2 * Math.PI) * sdn), ymax = Math.max(...dens, peak) * 1.1;
      const [g, w, h] = fit(), col = C(), B = 20, X = (x) => 8 + (w - 16) * x / (k + 1), Y = (v) => (h - B) * (1 - v / ymax);
      g.clearRect(0, 0, w, h); g.fillStyle = col.acc;
      dens.forEach((d, i) => { const x0 = X(lo + i * wdt), x1 = X(lo + (i + 1) * wdt); g.fillRect(x0, Y(d), x1 - x0 - 0.5, h - B - Y(d)); });
      g.strokeStyle = col.hot; g.lineWidth = 2; g.beginPath();
      for (let x = 0.5; x <= k + 0.5; x += 0.02) { const y = Math.exp(-(((x - mu) / sdn) ** 2) / 2) / (sdn * Math.sqrt(2 * Math.PI)); x === 0.5 ? g.moveTo(X(x), Y(y)) : g.lineTo(X(x), Y(y)); }
      g.stroke(); g.fillStyle = col.mute; g.font = "11px sans-serif";
      for (let t = 1; t <= k; t++) if (k <= 10 || t % 2 === 1) g.fillText(String(t), X(t) - 3, h - 5);
      res.innerHTML = `Mean of ${n.v} roll${n.v > 1 ? "s" : ""} of a ${k}-sided die: centre ${mu}, spread (standard deviation) ` +
        `<b>${sd1.toFixed(3)} / √${n.v} = ${sdn.toFixed(3)}</b>. The red curve is the normal curve with that centre and spread.`;
    };
    n = slider(ctl, "dice averaged (n)", 1, 100, 1, 1, (v) => String(v), () => draw());
    sides = slider(ctl, "sides", 4, 20, 1, 6, (v) => String(v), () => draw());
    [n, sides].forEach((s) => s.init());
    draw(); addEventListener("resize", draw);
  }

  const W = { bayes, lln, clt };
  document.querySelectorAll("[data-widget]").forEach((b) => W[b.dataset.widget] && W[b.dataset.widget](b));
})();
