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


  // ---- shared maths (same formulas as ugc/viz/distribution and coverage) ----
  const erf = (x) => { const s = Math.sign(x); x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return s * y; };
  const Phi = (x) => 0.5 * (1 + erf(x / Math.SQRT2));
  const lgamma = (z) => { const g = 7, c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
    12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
    if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - lgamma(1 - z);
    z -= 1; let a = c[0]; const t = z + g + 0.5; for (let i = 1; i < 9; i++) a += c[i] / (z + i);
    return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(a); };
  const zOf = (level) => { let lo = 0, hi = 10; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; Phi(m) < (1 + level) / 2 ? lo = m : hi = m; } return (lo + hi) / 2; };
  const gauss = (r) => { let u = 0; while (u === 0) u = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * r()); };
  function select(box, label, opts, value, on) {
    const row = el("label", { className: "lw-row" }), s = el("select");
    opts.forEach(([v, t]) => s.append(el("option", { value: v, selected: v === value }, t)));
    s.addEventListener("change", on); row.append(el("span", { className: "lw-lab" }, label), s); box.append(row);
    return { get v() { return s.value; } };
  }
  const nice = (span, k) => { const raw = (span || 1) / k, e = 10 ** Math.floor(Math.log10(raw)); return [1, 2, 5, 10].map((m) => m * e).find((s) => s >= raw); };  // same as viz/paths/render.py
  function axesY(g, col, L, Y, ticks, fmt) { g.font = "11px sans-serif"; g.fillStyle = col.mute; ticks.forEach((v) => g.fillText(fmt(v), 2, Y(v) + 4)); }

  // ---- Distribution explorer: shape, P(a <= X <= b), mean and spread ----
  function distribution(box) {
    const ctl = el("div", { className: "lw-ctl" }), ctl2 = el("div", { className: "lw-ctl" }); box.append(ctl, ctl2);
    const fit = canvas(box, 260), res = el("p", { className: "lw-res" }); box.append(res);
    let dist, P = {}, a, b;
    const spec = () => {
      const d = dist.v;
      if (d === "normal") return { d, mean: P.mu.v, sd: P.sigma.v, discrete: false, pdf: (x) => Math.exp(-(((x - P.mu.v) / P.sigma.v) ** 2) / 2) / (P.sigma.v * Math.sqrt(2 * Math.PI)),
        cdf: (x) => Phi((x - P.mu.v) / P.sigma.v), lo: P.mu.v - 4 * P.sigma.v, hi: P.mu.v + 4 * P.sigma.v, label: `N(${P.mu.v}, ${P.sigma.v}²)` };
      if (d === "exponential") { const r = P.rate.v; return { d, mean: 1 / r, sd: 1 / r, discrete: false, pdf: (x) => x < 0 ? 0 : r * Math.exp(-r * x),
        cdf: (x) => x <= 0 ? 0 : 1 - Math.exp(-r * x), lo: 0, hi: 6 / r, label: `Exp(${r})` }; }
      if (d === "binomial") { const n = P.n.v, q = P.p.v; return { d, mean: n * q, sd: Math.sqrt(n * q * (1 - q)), discrete: true, lo: 0, hi: n, label: `Bin(${n}, ${q})`,
        pmf: (k) => Math.exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * Math.log(q) + (n - k) * Math.log(1 - q)) }; }
      const lam = P.lam.v; return { d, mean: lam, sd: Math.sqrt(lam), discrete: true, lo: 0, hi: Math.ceil(lam + 5 * Math.sqrt(lam) + 5), label: `Poisson(${lam})`,
        pmf: (k) => Math.exp(-lam + k * Math.log(lam) - lgamma(k + 1)) };
    };
    const draw = () => {
      const S = spec(), [g, w, h] = fit(), col = C(), B = 22, L = 8;
      const show = (k, on) => { P[k].row.style.display = on ? "" : "none"; };  // .lw-row is display:flex, so `hidden` won't do
      ["mu", "sigma"].forEach((k) => show(k, S.d === "normal")); ["n", "p"].forEach((k) => show(k, S.d === "binomial"));
      show("lam", S.d === "poisson"); show("rate", S.d === "exponential");
      // a and b as fractions of the plotted range, so they make sense for every distribution
      let A = S.lo + (S.hi - S.lo) * a.v, Bv = S.lo + (S.hi - S.lo) * b.v; if (A > Bv) [A, Bv] = [Bv, A];
      if (S.discrete) { A = Math.ceil(A - 1e-9); Bv = Math.floor(Bv + 1e-9); }
      const X = (x) => L + (w - 2 * L) * (x - S.lo + (S.discrete ? 0.5 : 0)) / (S.hi - S.lo + (S.discrete ? 1 : 0));
      g.clearRect(0, 0, w, h);
      let prob;
      if (S.discrete) {
        const ks = [...Array(S.hi - S.lo + 1).keys()].map((i) => S.lo + i), ys = ks.map(S.pmf), ymax = Math.max(...ys) * 1.15, Y = (v) => (h - B) * (1 - v / ymax), bw = (X(1) - X(0)) * 0.8;
        ks.forEach((k, i) => { g.fillStyle = k >= A && k <= Bv ? col.hot : col.acc; g.fillRect(X(k) - bw / 2, Y(ys[i]), bw, h - B - Y(ys[i])); });
        prob = ks.reduce((s, k, i) => s + (k >= A && k <= Bv ? ys[i] : 0), 0);
        g.fillStyle = col.mute; g.font = "11px sans-serif"; const step = Math.max(1, Math.ceil(ks.length / 12));
        ks.forEach((k) => { if (k % step === 0) g.fillText(String(k), X(k) - 3, h - 5); });
      } else {
        const N = 300, xs = [...Array(N + 1).keys()].map((i) => S.lo + (S.hi - S.lo) * i / N), ys = xs.map(S.pdf), ymax = Math.max(...ys) * 1.15, Y = (v) => (h - B) * (1 - v / ymax);
        g.fillStyle = col.hot; g.globalAlpha = 0.35; g.beginPath(); g.moveTo(X(Math.max(A, S.lo)), Y(0));
        xs.forEach((x, i) => { if (x >= A && x <= Bv) g.lineTo(X(x), Y(ys[i])); }); g.lineTo(X(Math.min(Bv, S.hi)), Y(0)); g.fill(); g.globalAlpha = 1;
        g.strokeStyle = col.acc; g.lineWidth = 2.5; g.beginPath(); xs.forEach((x, i) => (i ? g.lineTo(X(x), Y(ys[i])) : g.moveTo(X(x), Y(ys[i])))); g.stroke();
        prob = S.cdf(Bv) - S.cdf(A);
        g.fillStyle = col.mute; g.font = "11px sans-serif"; const st = nice(S.hi - S.lo, 6);
        for (let x = Math.ceil(S.lo / st) * st; x <= S.hi + 1e-9; x += st) g.fillText((+x.toFixed(3)).toString(), X(x) - 6, h - 5);
      }
      g.setLineDash([5, 4]); g.strokeStyle = col.good; g.beginPath(); g.moveTo(X(S.mean), 6); g.lineTo(X(S.mean), h - B); g.stroke(); g.setLineDash([]);
      const f = (v) => (+v.toFixed(3)).toString();
      res.innerHTML = `X ~ ${S.label}: P(${f(A)} ≤ X ≤ ${f(Bv)}) = <b>${prob.toFixed(3)}</b> (${(100 * prob).toFixed(1)}%). ` +
        `Mean μ = <b>${f(S.mean)}</b> (green line), standard deviation σ = <b>${f(S.sd)}</b>.`;
    };
    dist = select(ctl, "distribution", [["normal", "normal"], ["binomial", "binomial"], ["poisson", "Poisson"], ["exponential", "exponential"]], "normal", () => draw());
    const add = (k, ...args) => { const s = slider(ctl, ...args, () => draw()); s.row = ctl.lastChild; P[k] = s; s.init(); };
    add("mu", "μ", -5, 5, 0.5, 0, (v) => String(v)); add("sigma", "σ", 0.2, 3, 0.1, 1, (v) => v.toFixed(1));
    add("n", "n", 1, 60, 1, 20, (v) => String(v)); add("p", "p", 0.02, 0.98, 0.02, 0.3, (v) => v.toFixed(2));
    add("lam", "λ", 0.5, 30, 0.5, 4, (v) => String(v)); add("rate", "rate", 0.1, 3, 0.1, 1, (v) => v.toFixed(1));
    a = slider(ctl2, "from a", 0, 1, 0.03125, 0.375, () => "", () => draw()); b = slider(ctl2, "to b", 0, 1, 0.03125, 0.625, () => "", () => draw());  // 1/32 steps: the defaults land exactly on mean ± sd for the normal
    draw(); addEventListener("resize", draw);
  }

  // ---- Coverage: many confidence intervals for a mean (sigma known) ----
  function coverage(box) {
    const ctl = el("div", { className: "lw-ctl" }); box.append(ctl);
    const fit = canvas(box, 320), res = el("p", { className: "lw-res" }); box.append(res);
    let level, n, K, seed = 5;
    const btn = el("button", { className: "btn btn-sm z-depth-0" }, "new samples"); btn.onclick = () => { seed++; draw(); };
    const draw = () => {
      const z = zOf(level.v), half = z / Math.sqrt(n.v), r = rng(seed), iv = [];
      for (let i = 0; i < K.v; i++) { let s = 0; for (let j = 0; j < n.v; j++) s += gauss(r); const m = s / n.v; iv.push([m - half, m + half, m - half <= 0 && 0 <= m + half]); }
      const [g, w, h] = fit(), col = C(), span = Math.max(1.2, ...iv.map(([a, b]) => Math.max(-a, b))) * 1.05, X = (x) => w / 2 + (w / 2 - 10) * x / span, dy = (h - 10) / K.v;
      g.clearRect(0, 0, w, h); g.strokeStyle = col.good; g.lineWidth = 2; g.beginPath(); g.moveTo(X(0), 0); g.lineTo(X(0), h); g.stroke();
      iv.forEach(([a, b, c], i) => { g.strokeStyle = c ? col.acc : col.hot; g.lineWidth = c ? 2 : 3; g.beginPath(); g.moveTo(X(a), 5 + i * dy + dy / 2); g.lineTo(X(b), 5 + i * dy + dy / 2); g.stroke(); });
      const cov = iv.filter((x) => x[2]).length;
      res.innerHTML = `<b>${cov}</b> of ${K.v} intervals (${(100 * cov / K.v).toFixed(1)}%) contain the true mean (green line); ` +
        `<b style="color:${col.hot}">${K.v - cov}</b> miss. Each is x̄ ± ${z.toFixed(3)}·σ/√${n.v} = x̄ ± ${half.toFixed(3)} (σ = 1). ` +
        `The method catches the truth ${(100 * level.v).toFixed(0)}% of the time in the long run; any one interval either did or didn't.`;
    };
    level = slider(ctl, "level", 0.8, 0.99, 0.01, 0.95, (v) => (100 * v).toFixed(0) + "%", () => draw());
    n = slider(ctl, "sample size n", 5, 200, 5, 20, (v) => String(v), () => draw());
    K = slider(ctl, "intervals", 20, 100, 10, 50, (v) => String(v), () => draw());
    [level, n, K].forEach((s) => s.init()); ctl.append(btn);
    draw(); addEventListener("resize", draw);
  }

  // ---- Time series: one path and its sample ACF vs the true ACF (same models as ugc/viz/ts.py) ----
  function acf(box) {
    const ctl = el("div", { className: "lw-ctl" }); box.append(ctl);
    const fitP = canvas(box, 150), fitA = canvas(box, 200), res = el("p", { className: "lw-res" }); box.append(res);
    let model, phi, theta, n, seed = 1; const LAGS = 20;
    const btn = el("button", { className: "btn btn-sm z-depth-0" }, "new path"); btn.onclick = () => { seed++; draw(); };
    const draw = () => {
      const m = model.v, r = rng(seed), N = n.v, z = [...Array(N + 201)].map(() => gauss(r)), x = new Array(N).fill(0);
      phi.row.style.display = m === "ar1" ? "" : "none"; theta.row.style.display = m === "ma1" ? "" : "none";
      if (m === "wn") for (let t = 0; t < N; t++) x[t] = z[t + 200];
      else if (m === "rw") { let s = 0; for (let t = 0; t < N; t++) { s += z[t + 200]; x[t] = s; } }
      else if (m === "ma1") for (let t = 0; t < N; t++) x[t] = z[t + 200] + theta.v * z[t + 199];
      else { let v = 0; for (let t = 1; t < N + 200; t++) { v = phi.v * v + z[t]; if (t >= 200) x[t - 200] = v; } }
      const mu = x.reduce((a, b) => a + b, 0) / N, xc = x.map((v) => v - mu), g0 = xc.reduce((s, v) => s + v * v, 0) / N;
      const sample = [...Array(LAGS + 1).keys()].map((h) => { let s = 0; for (let t = 0; t < N - h; t++) s += xc[t] * xc[t + h]; return s / N / g0; });
      const truth = m === "wn" ? sample.map((_, h) => (h ? 0 : 1)) : m === "ar1" ? sample.map((_, h) => phi.v ** h)
        : m === "ma1" ? sample.map((_, h) => (h === 0 ? 1 : h === 1 ? theta.v / (1 + theta.v ** 2) : 0)) : null;
      const col = C();
      { const [g, w, h] = fitP(), lo = Math.min(...x), hi = Math.max(...x), X = (t) => 30 + (w - 36) * t / (N - 1), Y = (v) => 6 + (h - 14) * (hi - v) / ((hi - lo) || 1);
        g.clearRect(0, 0, w, h); g.strokeStyle = col.mute; g.lineWidth = 1; g.beginPath(); g.moveTo(30, Y(0)); g.lineTo(w - 6, Y(0)); g.stroke();
        g.strokeStyle = col.acc; g.lineWidth = 1.5; g.beginPath(); x.forEach((v, t) => (t ? g.lineTo(X(t), Y(v)) : g.moveTo(X(t), Y(v)))); g.stroke();
        axesY(g, col, 30, Y, [lo, hi].map((v) => +v.toFixed(1)), (v) => String(v)); }
      { const [g, w, h] = fitA(), B = 18, lo = Math.min(-0.3, ...sample) - 0.05, X = (k) => 34 + (w - 44) * k / LAGS, Y = (v) => 6 + (h - B - 6) * (1 - v) / (1 - lo), band = 1.96 / Math.sqrt(N);
        g.clearRect(0, 0, w, h); g.strokeStyle = col.mute; g.lineWidth = 1; g.beginPath(); g.moveTo(34, Y(0)); g.lineTo(w - 6, Y(0)); g.stroke();
        g.setLineDash([5, 4]); [band, -band].forEach((v) => { g.beginPath(); g.moveTo(34, Y(v)); g.lineTo(w - 6, Y(v)); g.stroke(); }); g.setLineDash([]);
        g.strokeStyle = col.acc; g.lineWidth = 5; sample.forEach((v, k) => { g.beginPath(); g.moveTo(X(k), Y(0)); g.lineTo(X(k), Y(v)); g.stroke(); });
        if (truth) { g.fillStyle = col.hot; truth.forEach((v, k) => { g.beginPath(); g.arc(X(k), Y(v), 4, 0, 7); g.fill(); }); }
        axesY(g, col, 34, Y, [1, 0.5, 0], (v) => v.toFixed(1)); g.fillStyle = col.mute; for (let k = 0; k <= LAGS; k += 5) g.fillText(String(k), X(k) - 3, h - 3); }
      const out = sample.slice(1).filter((v) => Math.abs(v) > 1.96 / Math.sqrt(N)).length;
      res.innerHTML = (truth ? `Bars: sample ACF of this path (n = ${N}); red dots: the true ACF; dashed: ±1.96/√n = ±${(1.96 / Math.sqrt(N)).toFixed(3)}. ` +
        `<b>${out}</b> of ${LAGS} lags fall outside the band` + (m === "wn" ? ` (for white noise about 1 in 20 do, by chance).` : ".")
        : `A random walk is <b>not stationary</b>: it has no true ACF. Its sample ACF still exists, and it decays very slowly: that slow decay is the warning sign in real data.`) +
        ` Lag-1 sample autocorrelation: <b>${sample[1].toFixed(3)}</b>.`;
    };
    model = select(ctl, "model", [["ar1", "AR(1)"], ["ma1", "MA(1)"], ["wn", "white noise"], ["rw", "random walk"]], "ar1", () => draw());
    phi = slider(ctl, "φ", -0.95, 0.95, 0.05, 0.7, (v) => v.toFixed(2), () => draw()); phi.row = ctl.lastChild; phi.init();
    theta = slider(ctl, "θ", -2, 2, 0.1, 0.8, (v) => v.toFixed(1), () => draw()); theta.row = ctl.lastChild; theta.init();
    n = slider(ctl, "n", 50, 1000, 50, 200, (v) => String(v), () => draw()); n.init(); ctl.append(btn);
    draw(); addEventListener("resize", draw);
  }

  const W = { bayes, lln, clt, distribution, coverage, acf };
  document.querySelectorAll("[data-widget]").forEach((b) => W[b.dataset.widget] && W[b.dataset.widget](b));
})();
