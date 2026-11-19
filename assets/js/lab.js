/* =======================================================================
   MATHEMATICA — 8-Instrument Interactive Mathematical Laboratory
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const E = window.Expr;

  const css = (n, p) => getComputedStyle(document.documentElement).getPropertyValue(n).trim() || p;
  function pal() {
    return {
      bg: css("--plot-bg", "#fcfaf4"),
      grid: css("--plot-grid", "rgba(22,24,31,0.08)"),
      axis: css("--plot-axis", "rgba(22,24,31,0.42)"),
      fg: css("--fg", "#14161c"),
      mute: css("--fg-mute", "#5d6473"),
      faint: css("--fg-faint", "#848b99"),
      red: css("--accent", "#b33224"),
      blue: css("--accent-2", "#1b4d7e"),
      green: css("--accent-3", "#1d6b59"),
      gold: css("--accent-4", "#8f6315"),
      elev: css("--bg-elev", "#fefdf9")
    };
  }

  /* ------------------------------------------------------ canvas util */
  function setup(cv) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = cv.clientWidth || 720;
    const h = cv.clientHeight || parseInt(cv.getAttribute("height"), 10) || 450;
    cv.width = Math.round(w * dpr);
    cv.height = Math.round(h * dpr);
    const ctx = cv.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx: ctx, w: w, h: h };
  }

  function niceStep(raw) {
    const p = Math.pow(10, Math.floor(Math.log10(Math.abs(raw) || 1)));
    const n = raw / p;
    return (n < 1.5 ? 1 : n < 3.5 ? 2 : n < 7.5 ? 5 : 10) * p;
  }

  function fmt(v) {
    if (!isFinite(v)) return "—";
    const a = Math.abs(v);
    if (a < 1e-12) return "0";
    if (a >= 10000 || a < 0.001) return v.toExponential(2);
    return (Math.round(v * 1000) / 1000).toString();
  }

  /* Properly padded scientific frame so BOTH x and y tick labels are visible! */
  function plotFrame(g, opts) {
    const { ctx, w, h } = g;
    const o = opts || {};
    const P = pal();
    const padL = o.padL != null ? o.padL : 46;
    const padR = o.padR != null ? o.padR : 18;
    const padT = o.padT != null ? o.padT : 16;
    const padB = o.padB != null ? o.padB : 30;
    const pw = Math.max(40, w - padL - padR);
    const ph = Math.max(40, h - padT - padB);
    const x0 = o.x0, x1 = o.x1, y0 = o.y0, y1 = o.y1;
    const sx = (x) => padL + ((x - x0) / (x1 - x0)) * pw;
    const sy = (y) => padT + ph - ((y - y0) / (y1 - y0)) * ph;
    const ix = (px) => x0 + ((px - padL) / pw) * (x1 - x0);
    const iy = (py) => y0 + ((padT + ph - py) / ph) * (y1 - y0);

    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = P.bg;
    ctx.fillRect(0, 0, w, h);

    if (o.grid !== false) {
      const stepX = niceStep((x1 - x0) / 8);
      const stepY = niceStep((y1 - y0) / 6);
      ctx.strokeStyle = P.grid;
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let x = Math.ceil(x0 / stepX) * stepX; x <= x1 + 1e-9; x += stepX) {
        const px = Math.round(sx(x)) + 0.5;
        ctx.moveTo(px, padT); ctx.lineTo(px, padT + ph);
      }
      for (let y = Math.ceil(y0 / stepY) * stepY; y <= y1 + 1e-9; y += stepY) {
        const py = Math.round(sy(y)) + 0.5;
        ctx.moveTo(padL, py); ctx.lineTo(padL + pw, py);
      }
      ctx.stroke();

      // Crisp tick labels inside margins
      ctx.fillStyle = P.faint;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      for (let x = Math.ceil(x0 / stepX) * stepX; x <= x1 + 1e-9; x += stepX) {
        const px = sx(x);
        if (px >= padL - 2 && px <= padL + pw + 2) {
          ctx.fillText(fmt(x), px, padT + ph + 7);
        }
      }
      ctx.textAlign = "right";
      ctx.textBaseline = "middle";
      for (let y = Math.ceil(y0 / stepY) * stepY; y <= y1 + 1e-9; y += stepY) {
        const py = sy(y);
        if (py >= padT - 2 && py <= padT + ph + 2) {
          ctx.fillText(fmt(y), padL - 7, py);
        }
      }
    }

    // Frame border
    ctx.strokeStyle = P.grid;
    ctx.lineWidth = 1;
    ctx.strokeRect(padL + 0.5, padT + 0.5, pw, ph);

    // Coordinate axes
    ctx.strokeStyle = P.axis;
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    if (y0 <= 0 && y1 >= 0) {
      const py = Math.round(sy(0)) + 0.5;
      ctx.moveTo(padL, py); ctx.lineTo(padL + pw, py);
    }
    if (x0 <= 0 && x1 >= 0) {
      const px = Math.round(sx(0)) + 0.5;
      ctx.moveTo(px, padT); ctx.lineTo(px, padT + ph);
    }
    ctx.stroke();

    return { sx: sx, sy: sy, ix: ix, iy: iy, padL: padL, padT: padT, pw: pw, ph: ph };
  }

  function normCdf(z) {
    const s = z < 0 ? -1 : 1, x = Math.abs(z) / Math.SQRT2;
    const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) *
      t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return 0.5 * (1 + s * y);
  }
  function normPdf(z) { return Math.exp(-0.5 * z * z) / Math.sqrt(2 * Math.PI); }
  function randn() {
    let u = 0, v = 0;
    while (u === 0) u = Math.random();
    while (v === 0) v = Math.random();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  /* ====================================================== 1. PLOTTER */
  const Plot = (function () {
    const cv = $("#pCanvas");
    let ast = null, dast = null, err = null, lastFrame = null;
    const state = { range: 10, x0: 1.5, tangent: true, deriv: true, area: false, grid: true };

    function compile() {
      try {
        ast = E.parse($("#pFn").value);
        dast = E.differentiate(ast);
        err = null;
        $("#pFn").classList.remove("invalid");
        $("#pFnHint").textContent = "f′(x) = " + E.toString(dast);
      } catch (e) {
        err = e.message;
        ast = null;
        $("#pFn").classList.add("invalid");
        $("#pFnHint").textContent = "⚠ " + e.message;
      }
    }

    function simpson(f, a, b, n) {
      if (Math.abs(b - a) < 1e-12) return 0;
      const sign = b < a ? -1 : 1;
      const lo = Math.min(a, b), hi = Math.max(a, b);
      n = n % 2 ? n + 1 : n;
      const h = (hi - lo) / n;
      let s = (isFinite(f(lo)) ? f(lo) : 0) + (isFinite(f(hi)) ? f(hi) : 0);
      for (let i = 1; i < n; i++) {
        const v = f(lo + i * h);
        if (isFinite(v)) s += v * (i % 2 ? 4 : 2);
      }
      return sign * s * h / 3;
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const R = state.range;
      const ymax = Math.max(5, Math.min(10, R * 0.75));
      const p = plotFrame(g, { x0: -R, x1: R, y0: -ymax, y1: ymax, grid: state.grid });
      lastFrame = p;
      const ctx = g.ctx;

      if (err || !ast) {
        $("#pReadout").innerHTML = "Enter a valid expression, e.g. <b>sin(x) + 0.25*x</b>";
        return;
      }

      const f = (x) => E.evaluate(ast, x);
      const df = (x) => E.evaluate(dast, x);

      ctx.save();
      ctx.beginPath();
      ctx.rect(p.padL, p.padT, p.pw, p.ph);
      ctx.clip();

      // Signed area between 0 and x0 (strict-mode safe!)
      if (state.area) {
        const N = 400;
        ctx.beginPath();
        ctx.moveTo(p.sx(0), p.sy(0));
        for (let i = 0; i <= N; i++) {
          const x = (i / N) * state.x0;
          const y = f(x);
          if (!isFinite(y)) continue;
          ctx.lineTo(p.sx(x), p.sy(Math.max(-ymax, Math.min(ymax, y))));
        }
        ctx.lineTo(p.sx(state.x0), p.sy(0));
        ctx.closePath();
        ctx.fillStyle = P.gold;
        ctx.globalAlpha = 0.16;
        ctx.fill();
        ctx.globalAlpha = 1;
      }

      // Derivative curve
      if (state.deriv) {
        ctx.beginPath();
        let pen = false;
        for (let i = 0; i <= 800; i++) {
          const x = -R + (2 * R * i) / 800;
          const y = df(x);
          if (!isFinite(y) || Math.abs(y) > ymax * 4) { pen = false; continue; }
          const px = p.sx(x), py = p.sy(y);
          if (!pen) { ctx.moveTo(px, py); pen = true; } else ctx.lineTo(px, py);
        }
        ctx.strokeStyle = P.blue;
        ctx.lineWidth = 1.5;
        ctx.setLineDash([5, 4]);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      // Main curve f(x)
      ctx.beginPath();
      let pen = false;
      for (let i = 0; i <= 1200; i++) {
        const x = -R + (2 * R * i) / 1200;
        const y = f(x);
        if (!isFinite(y) || Math.abs(y) > ymax * 4) { pen = false; continue; }
        const px = p.sx(x), py = p.sy(y);
        if (!pen) { ctx.moveTo(px, py); pen = true; } else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.red;
      ctx.lineWidth = 2.3;
      ctx.lineJoin = "round";
      ctx.stroke();

      const x0 = state.x0, y0 = f(x0), m = df(x0);

      // Vertical guide at x0
      ctx.strokeStyle = P.grid;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(p.sx(x0), p.padT); ctx.lineTo(p.sx(x0), p.padT + p.ph);
      ctx.stroke();

      // Tangent line
      if (state.tangent && isFinite(y0) && isFinite(m)) {
        const dx = R * 0.28;
        ctx.beginPath();
        ctx.moveTo(p.sx(x0 - dx), p.sy(y0 - m * dx));
        ctx.lineTo(p.sx(x0 + dx), p.sy(y0 + m * dx));
        ctx.strokeStyle = P.green;
        ctx.lineWidth = 1.9;
        ctx.stroke();
      }

      if (isFinite(y0)) {
        ctx.beginPath();
        ctx.arc(p.sx(x0), p.sy(y0), 5.2, 0, Math.PI * 2);
        ctx.fillStyle = P.green;
        ctx.fill();
        ctx.strokeStyle = P.bg;
        ctx.lineWidth = 2;
        ctx.stroke();
      }
      ctx.restore();

      const area = simpson(f, 0, x0, 400);
      $("#pReadout").innerHTML =
        "x₀ = <b>" + fmt(x0) + "</b>    f(x₀) = <b>" + fmt(y0) + "</b>    f′(x₀) = <b>" + fmt(m) + "</b>\n" +
        "Signed integral ∫₀ˣ⁰ f(t) dt = <b>" + fmt(area) + "</b>\n" +
        "Symbolic derivative: f′(x) = <b>" + E.toString(dast) + "</b>";
    }

    function setX0FromEvent(e) {
      if (!lastFrame) return;
      const r = cv.getBoundingClientRect();
      const x = Math.max(-state.range, Math.min(state.range, lastFrame.ix(e.clientX - r.left)));
      state.x0 = Math.round(x * 20) / 20;
      $("#pX0").min = -state.range;
      $("#pX0").max = state.range;
      $("#pX0").value = state.x0;
      $("#pX0V").textContent = state.x0.toFixed(2);
      draw();
    }

    function init() {
      compile();
      $("#pFn").addEventListener("input", function () { compile(); draw(); });
      $$("[data-pfn]").forEach(function (b) {
        b.addEventListener("click", function () {
          $("#pFn").value = b.getAttribute("data-pfn");
          compile(); draw();
        });
      });
      $("#pRange").addEventListener("input", function (e) {
        state.range = +e.target.value;
        $("#pRangeV").textContent = "−" + state.range + " … " + state.range;
        $("#pX0").min = -state.range;
        $("#pX0").max = state.range;
        state.x0 = Math.max(-state.range, Math.min(state.range, state.x0));
        draw();
      });
      $("#pX0").addEventListener("input", function (e) {
        state.x0 = +e.target.value;
        $("#pX0V").textContent = state.x0.toFixed(2);
        draw();
      });
      $$(".tabpane[data-pane='plot'] [data-tg]").forEach(function (b) {
        b.addEventListener("click", function () {
          const k = b.getAttribute("data-tg");
          state[k] = !state[k];
          b.classList.toggle("on", state[k]);
          draw();
        });
      });
      let dragging = false;
      cv.addEventListener("pointerdown", function (e) { dragging = true; setX0FromEvent(e); });
      cv.addEventListener("pointermove", function (e) { if (dragging) setX0FromEvent(e); });
      window.addEventListener("pointerup", function () { dragging = false; });
      window.addEventListener("resize", draw);
      draw();
    }
    return { init: init, draw: draw };
  })();

  /* ====================================================== 2. RIEMANN */
  const Riemann = (function () {
    const cv = $("#rCanvas");
    const state = { n: 12, rule: "left", a: 0, b: 6.2832 };

    function evaluate() {
      try {
        const ast = E.parse($("#rFn").value);
        state.a = parseFloat($("#rA").value);
        state.b = parseFloat($("#rB").value);
        if (!isFinite(state.a) || !isFinite(state.b) || state.b <= state.a) throw new Error("Need a < b");
        return ast;
      } catch (e) { return null; }
    }

    function numericInt(f, a, b) {
      const n = 2000, h = (b - a) / n;
      let s = f(a) + f(b);
      for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2);
      return s * h / 3;
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const ast = evaluate();
      if (!ast) { $("#rReadout").textContent = "Enter a valid f(x) and interval a < b."; return; }
      const f = (x) => E.evaluate(ast, x);
      const a = state.a, b = state.b;
      let lo = 0, hi = 0;
      for (let i = 0; i <= 250; i++) {
        const y = f(a + (b - a) * i / 250);
        if (isFinite(y)) { lo = Math.min(lo, y); hi = Math.max(hi, y); }
      }
      const pad = (hi - lo) * 0.16 + 0.25;
      const p = plotFrame(g, { x0: a, x1: b, y0: lo - pad, y1: hi + pad });
      const ctx = g.ctx;

      const n = state.rule === "simp" && state.n % 2 ? state.n + 1 : state.n;
      const h = (b - a) / n;
      let sum = 0;
      const r0 = p.sy(0);

      // Draw quadrature shapes FIRST (underneath curve)
      ctx.fillStyle = P.blue;
      ctx.strokeStyle = P.blue;
      ctx.lineWidth = 1;

      if (state.rule === "trap") {
        for (let i = 0; i < n; i++) {
          const x1 = a + i * h, x2 = x1 + h;
          const y1 = f(x1), y2 = f(x2);
          sum += 0.5 * (y1 + y2) * h;
          ctx.beginPath();
          ctx.moveTo(p.sx(x1), r0);
          ctx.lineTo(p.sx(x1), p.sy(y1));
          ctx.lineTo(p.sx(x2), p.sy(y2));
          ctx.lineTo(p.sx(x2), r0);
          ctx.closePath();
          ctx.globalAlpha = 0.14; ctx.fill();
          ctx.globalAlpha = 0.55; ctx.stroke();
          ctx.globalAlpha = 1;
        }
      } else if (state.rule === "simp") {
        // Draw exact quadratic Lagrange interpolant over each pair [x0, x2]
        for (let i = 0; i < n; i += 2) {
          const x0 = a + i * h, xm = x0 + h, x2 = x0 + 2 * h;
          const y0 = f(x0), ym = f(xm), y2 = f(x2);
          sum += (h / 3) * (y0 + 4 * ym + y2);
          ctx.beginPath();
          ctx.moveTo(p.sx(x0), r0);
          for (let k = 0; k <= 16; k++) {
            const t = k / 16;
            const xx = x0 + 2 * h * t;
            // Lagrange basis on t in [0, 1] with nodes 0, 0.5, 1
            const L0 = (t - 0.5) * (t - 1) / 0.5;
            const Lm = t * (t - 1) / -0.25;
            const L2 = t * (t - 0.5) / 0.5;
            const yy = y0 * L0 + ym * Lm + y2 * L2;
            ctx.lineTo(p.sx(xx), p.sy(yy));
          }
          ctx.lineTo(p.sx(x2), r0);
          ctx.closePath();
          ctx.globalAlpha = 0.15; ctx.fill();
          ctx.globalAlpha = 0.6; ctx.stroke();
          ctx.globalAlpha = 1;
        }
      } else {
        for (let i = 0; i < n; i++) {
          const xL = a + i * h;
          const xs = state.rule === "left" ? xL : state.rule === "right" ? xL + h : xL + 0.5 * h;
          const y = f(xs);
          sum += y * h;
          const rx = p.sx(xL), rw = p.sx(xL + h) - rx, ry = p.sy(y);
          ctx.globalAlpha = 0.14;
          ctx.fillRect(rx, Math.min(ry, r0), rw, Math.abs(r0 - ry));
          ctx.globalAlpha = 0.55;
          ctx.strokeRect(rx, Math.min(ry, r0), rw, Math.abs(r0 - ry));
          ctx.globalAlpha = 1;
        }
      }

      // Draw true curve on top
      ctx.beginPath();
      let pen = false;
      for (let i = 0; i <= 900; i++) {
        const x = a + (b - a) * i / 900;
        const y = f(x);
        if (!isFinite(y)) { pen = false; continue; }
        const px = p.sx(x), py = p.sy(y);
        if (!pen) { ctx.moveTo(px, py); pen = true; } else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.red;
      ctx.lineWidth = 2.3;
      ctx.stroke();

      const exact = numericInt(f, a, b);
      $("#rReadout").innerHTML =
        "Rule: <b>" + state.rule + "</b>    n = <b>" + n + "</b>    Δx = <b>" + fmt(h) + "</b>\n" +
        "Approximation ≈ <b>" + fmt(sum) + "</b>     Exact integral ≈ <b>" + fmt(exact) + "</b>\n" +
        "Absolute error |Sₙ − I| = <b>" + fmt(Math.abs(sum - exact)) + "</b>";
    }

    function init() {
      $("#rN").addEventListener("input", function (e) {
        state.n = +e.target.value;
        $("#rNVal").textContent = state.n;
        draw();
      });
      ["#rFn", "#rA", "#rB"].forEach(function (s) { $(s).addEventListener("input", draw); });
      $$("[data-rfn]").forEach(function (b) {
        b.addEventListener("click", function () {
          $("#rFn").value = b.getAttribute("data-rfn");
          $("#rA").value = b.getAttribute("data-ra");
          $("#rB").value = b.getAttribute("data-rb");
          draw();
        });
      });
      $$("[data-rule]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-rule]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.rule = b.getAttribute("data-rule");
          draw();
        });
      });
      window.addEventListener("resize", draw);
      draw();
    }
    return { init: init, draw: draw };
  })();

  /* ====================================================== 3. DESCENT */
  const Descent = (function () {
    const cv = $("#dCanvas");
    const state = {
      lr: 0.08, mom: 0.80, loss: "bowl", opti: "sgd", start: "a",
      x: -2.4, y: 1.9, vx: 0, vy: 0, mx: 0, my: 0, v2x: 0, v2y: 0,
      path: [], iter: 0
    };
    let lastFrame = null;

    function loss(x, y) {
      if (state.loss === "bowl") return 0.5 * (x * x + 4.5 * y * y);
      if (state.loss === "saddle") return 0.5 * (x * x - y * y);
      return (1 - x) * (1 - x) + 12 * (y - x * x) * (y - x * x); // well-scaled Rosenbrock
    }
    function grad(x, y) {
      if (state.loss === "bowl") return [x, 4.5 * y];
      if (state.loss === "saddle") return [x, -y];
      return [-2 * (1 - x) - 48 * x * (y - x * x), 24 * (y - x * x)];
    }
    const STARTS = { a: [-2.2, 1.8], b: [2.4, -1.5], c: [-1.4, -1.6] };

    function setStart(sx, sy) {
      state.x = sx; state.y = sy;
      state.vx = 0; state.vy = 0;
      state.mx = 0; state.my = 0;
      state.v2x = 0; state.v2y = 0;
      state.path = [[sx, sy]];
      state.iter = 0;
    }

    function reset() {
      const s = STARTS[state.start];
      setStart(s[0], s[1]);
    }

    function step() {
      const g = grad(state.x, state.y);
      // Clamp extreme gradients to avoid NaN divergence on Rosenbrock
      const gn = Math.hypot(g[0], g[1]);
      const cap = 40;
      const gx = gn > cap ? (g[0] / gn) * cap : g[0];
      const gy = gn > cap ? (g[1] / gn) * cap : g[1];
      state.iter++;

      if (state.opti === "sgd") {
        state.x -= state.lr * gx;
        state.y -= state.lr * gy;
      } else if (state.opti === "mom") {
        state.vx = state.mom * state.vx - state.lr * gx;
        state.vy = state.mom * state.vy - state.lr * gy;
        state.x += state.vx;
        state.y += state.vy;
      } else {
        // Adam
        const b1 = 0.9, b2 = 0.999, eps = 1e-8;
        state.mx = b1 * state.mx + (1 - b1) * gx;
        state.my = b1 * state.my + (1 - b1) * gy;
        state.v2x = b2 * state.v2x + (1 - b2) * gx * gx;
        state.v2y = b2 * state.v2y + (1 - b2) * gy * gy;
        const mxh = state.mx / (1 - Math.pow(b1, state.iter));
        const myh = state.my / (1 - Math.pow(b1, state.iter));
        const vxh = state.v2x / (1 - Math.pow(b2, state.iter));
        const vyh = state.v2y / (1 - Math.pow(b2, state.iter));
        state.x -= state.lr * mxh / (Math.sqrt(vxh) + eps);
        state.y -= state.lr * myh / (Math.sqrt(vyh) + eps);
      }

      state.x = Math.max(-5, Math.min(5, state.x));
      state.y = Math.max(-5, Math.min(5, state.y));
      state.path.push([state.x, state.y]);
      if (state.path.length > 600) state.path.shift();
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const R = 3.2;
      const p = plotFrame(g, { x0: -R, x1: R, y0: -R, y1: R });
      lastFrame = p;
      const ctx = g.ctx;

      // Exact Marching-Squares contours on a 72x56 grid (works accurately for Bowl, Saddle AND Rosenbrock!)
      const NX = 72, NY = 56;
      const vals = [];
      for (let j = 0; j <= NY; j++) {
        const row = [];
        const y = -R + (2 * R * j) / NY;
        for (let i = 0; i <= NX; i++) {
          const x = -R + (2 * R * i) / NX;
          row.push(loss(x, y));
        }
        vals.push(row);
      }
      const levels = state.loss === "saddle"
        ? [-4, -2.5, -1.2, -0.4, 0, 0.4, 1.2, 2.5, 4]
        : state.loss === "rosen"
          ? [0.15, 0.6, 1.8, 4.5, 10, 22, 45, 90]
          : [0.2, 0.6, 1.3, 2.4, 4, 6.5, 10, 15];

      ctx.save();
      ctx.beginPath();
      ctx.rect(p.padL, p.padT, p.pw, p.ph);
      ctx.clip();

      levels.forEach(function (lvl, li) {
        ctx.beginPath();
        for (let j = 0; j < NY; j++) {
          const y0 = -R + (2 * R * j) / NY, y1 = -R + (2 * R * (j + 1)) / NY;
          for (let i = 0; i < NX; i++) {
            const x0 = -R + (2 * R * i) / NX, x1 = -R + (2 * R * (i + 1)) / NX;
            const v00 = vals[j][i], v10 = vals[j][i + 1], v11 = vals[j + 1][i + 1], v01 = vals[j + 1][i];
            const pts = [];
            function edge(ax, ay, va, bx, by, vb) {
              if ((va < lvl && vb >= lvl) || (vb < lvl && va >= lvl)) {
                const t = (lvl - va) / ((vb - va) || 1e-12);
                pts.push([ax + t * (bx - ax), ay + t * (by - ay)]);
              }
            }
            edge(x0, y0, v00, x1, y0, v10);
            edge(x1, y0, v10, x1, y1, v11);
            edge(x1, y1, v11, x0, y1, v01);
            edge(x0, y1, v01, x0, y0, v00);
            if (pts.length >= 2) {
              ctx.moveTo(p.sx(pts[0][0]), p.sy(pts[0][1]));
              ctx.lineTo(p.sx(pts[1][0]), p.sy(pts[1][1]));
            }
          }
        }
        ctx.strokeStyle = (state.loss === "saddle" && lvl < 0) ? P.gold : P.blue;
        ctx.globalAlpha = 0.28 + (li % 3) * 0.08;
        ctx.lineWidth = 1.05;
        ctx.stroke();
      });
      ctx.globalAlpha = 1;

      // Global minimum marker
      const minPt = state.loss === "rosen" ? [1, 1] : [0, 0];
      ctx.beginPath();
      ctx.arc(p.sx(minPt[0]), p.sy(minPt[1]), 4.5, 0, Math.PI * 2);
      ctx.strokeStyle = P.green;
      ctx.lineWidth = 2;
      ctx.stroke();

      // Trajectory path
      if (state.path.length > 1) {
        ctx.beginPath();
        state.path.forEach(function (pt, i) {
          const px = p.sx(pt[0]), py = p.sy(pt[1]);
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        });
        ctx.strokeStyle = P.red;
        ctx.lineWidth = 2.2;
        ctx.stroke();
      }

      // Current iterate
      ctx.beginPath();
      ctx.arc(p.sx(state.x), p.sy(state.y), 5.8, 0, Math.PI * 2);
      ctx.fillStyle = P.red;
      ctx.fill();
      ctx.strokeStyle = P.bg;
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.restore();

      const gr = grad(state.x, state.y);
      $("#dReadout").innerHTML =
        "Surface: <b>" + state.loss + "</b>   Optimizer: <b>" + state.opti.toUpperCase() +
        "</b>   η = <b>" + state.lr.toFixed(2) + "</b>   β = <b>" + state.mom.toFixed(2) + "</b>\n" +
        "Iteration: <b>" + state.iter + "</b>   ‖∇L‖₂ = <b>" + fmt(Math.hypot(gr[0], gr[1])) +
        "</b>   L(θ) = <b>" + fmt(loss(state.x, state.y)) + "</b>\n" +
        "θ = (<b>" + fmt(state.x) + "</b>, <b>" + fmt(state.y) + "</b>)   (click anywhere on the contour map to place θ₀)";
    }

    let timer = null;
    function init() {
      $("#dLr").addEventListener("input", function (e) {
        state.lr = +e.target.value / 100;
        $("#dLrV").textContent = state.lr.toFixed(2);
        draw();
      });
      $("#dMom").addEventListener("input", function (e) {
        state.mom = +e.target.value / 100;
        $("#dMomV").textContent = state.mom.toFixed(2);
        draw();
      });
      $$("[data-loss]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-loss]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.loss = b.getAttribute("data-loss");
          reset(); draw();
        });
      });
      $$("[data-opti]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-opti]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.opti = b.getAttribute("data-opti");
          reset(); draw();
        });
      });
      $$("[data-start]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-start]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.start = b.getAttribute("data-start");
          reset(); draw();
        });
      });
      cv.addEventListener("click", function (e) {
        if (!lastFrame) return;
        const r = cv.getBoundingClientRect();
        const x = Math.max(-3.1, Math.min(3.1, lastFrame.ix(e.clientX - r.left)));
        const y = Math.max(-3.1, Math.min(3.1, lastFrame.iy(e.clientY - r.top)));
        setStart(x, y);
        draw();
      });
      $("#dPlay").addEventListener("click", function () {
        if (timer) { clearInterval(timer); timer = null; $("#dPlay").textContent = "Run"; return; }
        $("#dPlay").textContent = "Pause";
        timer = setInterval(function () { step(); draw(); }, 22);
      });
      $("#dReset").addEventListener("click", function () { reset(); draw(); });
      window.addEventListener("resize", draw);
      reset(); draw();
    }
    return { init: init, draw: draw };
  })();

  /* ======================================================= 4. OPTION */
  const Option = (function () {
    const cv = $("#oCanvas");
    const state = { type: "call", S: 100, K: 100, vol: 0.25, r: 0.05, T: 1, showDelta: true };

    function bsm(S, K, T, vol, r) {
      const sqT = Math.sqrt(T);
      const d1 = (Math.log(S / K) + (r + 0.5 * vol * vol) * T) / (vol * sqT);
      const d2 = d1 - vol * sqT;
      const df = Math.exp(-r * T);
      const call = S * normCdf(d1) - K * df * normCdf(d2);
      const put = K * df * normCdf(-d2) - S * normCdf(-d1);
      const pdf1 = normPdf(d1);
      const gamma = pdf1 / (S * vol * sqT);
      const vega = S * pdf1 * sqT / 100;
      const thetaC = (-(S * pdf1 * vol) / (2 * sqT) - r * K * df * normCdf(d2)) / 365;
      const thetaP = (-(S * pdf1 * vol) / (2 * sqT) + r * K * df * normCdf(-d2)) / 365;
      return {
        call: call, put: put, d1: d1, d2: d2,
        delta: state.type === "call" ? normCdf(d1) : normCdf(d1) - 1,
        gamma: gamma, vega: vega,
        theta: state.type === "call" ? thetaC : thetaP
      };
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const { S, K, T, vol, r } = state;
      const lo = Math.max(10, K * 0.4), hi = K * 1.65;
      const yMax = K * 0.78;
      const p = plotFrame(g, { x0: lo, x1: hi, y0: -K * 0.06, y1: yMax });
      const ctx = g.ctx;
      const pr = bsm(S, K, T, vol, r);

      // Expiry payoff
      ctx.beginPath();
      for (let i = 0; i <= 300; i++) {
        const x = lo + (hi - lo) * i / 300;
        const pay = state.type === "call" ? Math.max(0, x - K) : Math.max(0, K - x);
        const px = p.sx(x), py = p.sy(pay);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.faint;
      ctx.lineWidth = 1.5;
      ctx.setLineDash([6, 4]);
      ctx.stroke();
      ctx.setLineDash([]);

      // Optional Delta curve (scaled cleanly to plot height)
      if (state.showDelta) {
        ctx.beginPath();
        for (let i = 0; i <= 300; i++) {
          const x = lo + (hi - lo) * i / 300;
          const res = bsm(x, K, T, vol, r);
          const mag = Math.abs(res.delta) * yMax * 0.82;
          const px = p.sx(x), py = p.sy(mag);
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.strokeStyle = P.blue;
        ctx.lineWidth = 1.5;
        ctx.setLineDash([3, 3]);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      // Today's Black-Scholes price
      ctx.beginPath();
      for (let i = 0; i <= 300; i++) {
        const x = lo + (hi - lo) * i / 300;
        const res = bsm(x, K, T, vol, r);
        const y = state.type === "call" ? res.call : res.put;
        const px = p.sx(x), py = p.sy(y);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.red;
      ctx.lineWidth = 2.5;
      ctx.stroke();

      // Spot vertical marker
      ctx.beginPath();
      ctx.moveTo(p.sx(S), p.padT); ctx.lineTo(p.sx(S), p.sy(0));
      ctx.strokeStyle = P.green;
      ctx.lineWidth = 1.25;
      ctx.stroke();

      const spotY = state.type === "call" ? pr.call : pr.put;
      ctx.beginPath();
      ctx.arc(p.sx(S), p.sy(spotY), 5.5, 0, Math.PI * 2);
      ctx.fillStyle = P.green;
      ctx.fill();
      ctx.strokeStyle = P.bg;
      ctx.lineWidth = 2;
      ctx.stroke();

      // Legend
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillStyle = P.red; ctx.fillText("— BSM Price V(S,0)", p.padL + 10, p.padT + 14);
      ctx.fillStyle = P.faint; ctx.fillText("-- Expiry Payoff", p.padL + 10, p.padT + 30);
      if (state.showDelta) {
        ctx.fillStyle = P.blue; ctx.fillText("·· |Delta Δ(S)| (scaled)", p.padL + 10, p.padT + 46);
      }

      const parity = S - K * Math.exp(-r * T);
      $("#oReadout").innerHTML =
        "Black–Scholes–Merton: V = <b>" + fmt(spotY) + "</b>   (d₁ = " + fmt(pr.d1) + ", d₂ = " + fmt(pr.d2) + ")\n" +
        "Greeks: Δ = <b>" + fmt(pr.delta) + "</b>   Γ = <b>" + pr.gamma.toFixed(4) +
        "</b>   Vega = <b>" + fmt(pr.vega) + "</b>/1%   Θ = <b>" + fmt(pr.theta) + "</b>/day\n" +
        "Put–Call Parity: C − P = <b>" + fmt(pr.call - pr.put) + "</b>   S₀ − Ke⁻ʳᵀ = <b>" + fmt(parity) + "</b>";
    }

    function init() {
      function upd() {
        state.S = +$("#oS").value; state.K = +$("#oK").value;
        state.vol = +$("#oVol").value / 100; state.r = +$("#oR").value / 100;
        state.T = +$("#oT").value / 10;
        $("#oSV").textContent = state.S; $("#oKV").textContent = state.K;
        $("#oVolV").textContent = Math.round(state.vol * 100) + "%";
        $("#oRV").textContent = (state.r * 100).toFixed(1) + "%";
        $("#oTV").textContent = state.T.toFixed(1);
        draw();
      }
      ["#oS", "#oK", "#oVol", "#oR", "#oT"].forEach(function (s) { $(s).addEventListener("input", upd); });
      $$("[data-opt]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-opt]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.type = b.getAttribute("data-opt");
          draw();
        });
      });
      const dg = $("[data-ogreek]");
      if (dg) dg.addEventListener("click", function () {
        state.showDelta = !state.showDelta;
        dg.classList.toggle("on", state.showDelta);
        draw();
      });
      window.addEventListener("resize", draw);
      upd();
    }
    return { init: init, draw: draw };
  })();

  /* ======================================================== 5. PROB */
  const Prob = (function () {
    const cv = $("#bCanvas");
    const state = { dist: "normal", n: 4000, bins: 30, hist: true, clt: true, gauss: true };

    function drawOne() {
      switch (state.dist) {
        case "uniform": return Math.random();
        case "normal": return randn();
        case "exp": return -Math.log(1 - Math.random());
        case "cauchy": return Math.tan(Math.PI * (Math.random() - 0.5));
        case "poisson": {
          let L = Math.exp(-3), k = 0, p = 1;
          do { k++; p *= Math.random(); } while (p > L);
          return k - 1;
        }
      }
      return 0;
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const ctx = g.ctx;
      const data = [];
      for (let i = 0; i < state.n; i++) data.push(drawOne());

      // Clip extreme Cauchy outliers for readable plotting
      const view = state.dist === "cauchy" ? data.filter(function (v) { return Math.abs(v) <= 10; }) : data;
      let lo = state.dist === "uniform" ? -0.15 : state.dist === "exp" ? -0.2 : state.dist === "poisson" ? -0.5 : -4.2;
      let hi = state.dist === "uniform" ? 1.15 : state.dist === "exp" ? 6.5 : state.dist === "poisson" ? 11.5 : 4.2;
      if (state.dist === "cauchy") { lo = -10; hi = 10; }
      const p = plotFrame(g, { x0: lo, x1: hi, y0: 0, y1: 1.08 });

      if (state.hist) {
        const B = state.bins;
        const counts = new Array(B).fill(0);
        view.forEach(function (v) {
          if (v < lo || v > hi) return;
          const k = Math.min(B - 1, Math.floor(((v - lo) / (hi - lo)) * B));
          counts[k]++;
        });
        const mx = Math.max.apply(null, counts) || 1;
        const bw = (hi - lo) / B;
        for (let k = 0; k < B; k++) {
          const x = lo + k * bw, y = counts[k] / mx;
          const px = p.sx(x), rw = Math.max(1, p.sx(x + bw) - px - 1);
          ctx.fillStyle = P.gold; ctx.globalAlpha = 0.25;
          ctx.fillRect(px, p.sy(y), rw, p.sy(0) - p.sy(y));
          ctx.strokeStyle = P.gold; ctx.globalAlpha = 0.72;
          ctx.strokeRect(px, p.sy(y), rw, p.sy(0) - p.sy(y));
        }
        ctx.globalAlpha = 1;
      }

      if (state.gauss) {
        const dens = state.dist === "normal" ? normPdf
          : state.dist === "uniform" ? function (x) { return (x >= 0 && x <= 1) ? 1 : 0; }
          : state.dist === "exp" ? function (x) { return x >= 0 ? Math.exp(-x) : 0; }
          : state.dist === "cauchy" ? function (x) { return 1 / (Math.PI * (1 + x * x)); }
          : null;
        if (dens) {
          const peak = state.dist === "uniform" ? 1 : state.dist === "cauchy" ? 1 / Math.PI
            : state.dist === "exp" ? 1 : normPdf(0);
          ctx.beginPath();
          for (let i = 0; i <= 400; i++) {
            const x = lo + (hi - lo) * i / 400;
            const px = p.sx(x), py = p.sy(dens(x) / peak);
            if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
          }
          ctx.strokeStyle = P.red;
          ctx.lineWidth = 2.2;
          ctx.stroke();
        }
      }

      if (state.clt) {
        const groups = 160, per = 25, means = [];
        for (let gr = 0; gr < groups; gr++) {
          let s = 0;
          for (let i = 0; i < per; i++) s += drawOne();
          means.push(s / per);
        }
        const sorted = means.slice().sort(function (a, b) { return a - b; });
        const mlo = sorted[Math.floor(groups * 0.03)];
        const mhi = sorted[Math.floor(groups * 0.97)];
        const B = 20, counts = new Array(B).fill(0);
        means.forEach(function (v) {
          if (v < mlo || v > mhi) return;
          const k = Math.min(B - 1, Math.floor(((v - mlo) / ((mhi - mlo) || 1)) * B));
          counts[k]++;
        });
        const mmax = Math.max.apply(null, counts) || 1;
        const iw = Math.min(250, p.pw * 0.36), ih = 104;
        const ix = p.padL + p.pw - iw - 12, iy = p.padT + 10;
        ctx.fillStyle = P.elev;
        ctx.strokeStyle = P.axis;
        ctx.lineWidth = 1;
        ctx.fillRect(ix, iy, iw, ih);
        ctx.strokeRect(ix, iy, iw, ih);
        for (let k = 0; k < B; k++) {
          const x = ix + 8 + (k / B) * (iw - 16);
          const hh = (counts[k] / mmax) * (ih - 32);
          ctx.fillStyle = P.blue; ctx.globalAlpha = 0.55;
          ctx.fillRect(x, iy + ih - 10 - hh, (iw - 16) / B - 1, hh);
        }
        ctx.globalAlpha = 1;
        ctx.fillStyle = P.blue;
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.textAlign = "left";
        ctx.fillText("CLT: means of n=25", ix + 8, iy + 14);
      }

      let sum = 0, sum2 = 0;
      data.forEach(function (v) { sum += v; sum2 += v * v; });
      const mean = sum / data.length;
      const sd = Math.sqrt(Math.max(0, sum2 / data.length - mean * mean));
      $("#bReadout").innerHTML =
        "Distribution: <b>" + state.dist + "</b>   Samples N = <b>" + state.n + "</b>\n" +
        "Sample mean x̄ = <b>" + fmt(mean) + "</b>   Sample std s = <b>" + fmt(sd) + "</b>" +
        (state.dist === "cauchy" ? "\nNote: Cauchy has infinite mean & variance — CLT intentionally does NOT converge to a Gaussian!" : "");
    }

    function init() {
      $("#bDist").addEventListener("change", function (e) { state.dist = e.target.value; draw(); });
      $("#bN").addEventListener("input", function (e) { state.n = +e.target.value; $("#bNV").textContent = state.n; draw(); });
      $("#bB").addEventListener("input", function (e) { state.bins = +e.target.value; $("#bBV").textContent = state.bins; draw(); });
      $("#bResample").addEventListener("click", draw);
      $$(".tabpane[data-pane='prob'] [data-tg]").forEach(function (b) {
        b.addEventListener("click", function () {
          const k = b.getAttribute("data-tg");
          state[k] = !state[k];
          b.classList.toggle("on", state[k]);
          draw();
        });
      });
      window.addEventListener("resize", draw);
      draw();
    }
    return { init: init, draw: draw };
  })();

  /* ====================================================== 6. LINALG */
  const LinAlg = (function () {
    const cv = $("#lCanvas");
    const state = { grid: true, eig: true, svd: true, anim: true };
    let t = 1, raf = null;

    function getM() {
      return [
        parseFloat($("#m00").value) || 0, parseFloat($("#m01").value) || 0,
        parseFloat($("#m10").value) || 0, parseFloat($("#m11").value) || 0
      ];
    }

    function lerpM(M, s) {
      return [1 + (M[0] - 1) * s, M[1] * s, M[2] * s, 1 + (M[3] - 1) * s];
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const M = getM();
      const A = state.anim ? lerpM(M, 0.5 - 0.5 * Math.cos(t)) : M;
      const R = 3.2;
      const p = plotFrame(g, { x0: -R, x1: R, y0: -R * 0.72, y1: R * 0.72 });
      const ctx = g.ctx;
      const map = (x, y) => [A[0] * x + A[1] * y, A[2] * x + A[3] * y];

      ctx.save();
      ctx.beginPath();
      ctx.rect(p.padL, p.padT, p.pw, p.ph);
      ctx.clip();

      if (state.grid) {
        ctx.strokeStyle = P.blue;
        ctx.globalAlpha = 0.22;
        ctx.lineWidth = 1;
        ctx.beginPath();
        for (let i = -4; i <= 4; i++) {
          const a = map(i, -4), b = map(i, 4);
          ctx.moveTo(p.sx(a[0]), p.sy(a[1])); ctx.lineTo(p.sx(b[0]), p.sy(b[1]));
          const c = map(-4, i), d = map(4, i);
          ctx.moveTo(p.sx(c[0]), p.sy(c[1])); ctx.lineTo(p.sx(d[0]), p.sy(d[1]));
        }
        ctx.stroke();
        ctx.globalAlpha = 1;
      }

      // Reference unit circle
      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const th = (i / 120) * Math.PI * 2;
        const px = p.sx(Math.cos(th)), py = p.sy(Math.sin(th));
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.faint;
      ctx.setLineDash([4, 4]);
      ctx.lineWidth = 1.2;
      ctx.stroke();
      ctx.setLineDash([]);

      // Image of unit circle under A (singular ellipse!)
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const th = (i / 160) * Math.PI * 2;
        const pt = map(Math.cos(th), Math.sin(th));
        const px = p.sx(pt[0]), py = p.sy(pt[1]);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.closePath();
      ctx.fillStyle = P.blue; ctx.globalAlpha = 0.08; ctx.fill(); ctx.globalAlpha = 1;
      ctx.strokeStyle = P.blue;
      ctx.lineWidth = 2.2;
      ctx.stroke();

      // Basis vectors Ae1, Ae2
      function vec(x, y, color, label) {
        ctx.beginPath();
        ctx.moveTo(p.sx(0), p.sy(0));
        ctx.lineTo(p.sx(x), p.sy(y));
        ctx.strokeStyle = color;
        ctx.lineWidth = 2.1;
        ctx.stroke();
        ctx.fillStyle = color;
        ctx.font = "11px 'JetBrains Mono', monospace";
        ctx.fillText(label, p.sx(x) + 6, p.sy(y) - 4);
      }
      vec(A[0], A[2], P.gold, "Ae₁");
      vec(A[1], A[3], P.green, "Ae₂");

      // SVD of full target matrix M
      const b00 = M[0] * M[0] + M[1] * M[1];
      const b01 = M[0] * M[2] + M[1] * M[3];
      const b11 = M[2] * M[2] + M[3] * M[3];
      const bTr = b00 + b11;
      const bD = Math.sqrt(Math.max(0, (b00 - b11) * (b00 - b11) + 4 * b01 * b01));
      const sig1 = Math.sqrt(Math.max(0, (bTr + bD) / 2));
      const sig2 = Math.sqrt(Math.max(0, (bTr - bD) / 2));
      if (state.svd) {
        // Compute current A's singular axes
        const c00 = A[0] * A[0] + A[1] * A[1], c01 = A[0] * A[2] + A[1] * A[3], c11 = A[2] * A[2] + A[3] * A[3];
        const cD = Math.sqrt(Math.max(0, (c00 - c11) * (c00 - c11) + 4 * c01 * c01));
        const s1 = Math.sqrt(Math.max(0, (c00 + c11 + cD) / 2));
        const s2 = Math.sqrt(Math.max(0, (c00 + c11 - cD) / 2));
        const ang = 0.5 * Math.atan2(2 * c01, c00 - c11);
        vec(Math.cos(ang) * s1, Math.sin(ang) * s1, P.red, "σ₁u₁");
        vec(-Math.sin(ang) * s2, Math.cos(ang) * s2, P.red, "σ₂u₂");
      }

      // Eigenvalues & real eigenvectors of M
      const tr = M[0] + M[3], det = M[0] * M[3] - M[1] * M[2];
      const disc = tr * tr - 4 * det;
      if (disc >= 0) {
        const l1 = (tr + Math.sqrt(disc)) / 2, l2 = (tr - Math.sqrt(disc)) / 2;
        $("#lE1").textContent = fmt(l1);
        $("#lE2").textContent = fmt(l2);
        if (state.eig) {
          [l1, l2].forEach(function (lam) {
            let vx = M[1], vy = lam - M[0];
            if (Math.hypot(vx, vy) < 1e-6) { vx = lam - M[3]; vy = M[2]; }
            const len = Math.hypot(vx, vy);
            if (len > 1e-6) {
              vx /= len; vy /= len;
              ctx.beginPath();
              ctx.moveTo(p.sx(-vx * 3), p.sy(-vy * 3));
              ctx.lineTo(p.sx(vx * 3), p.sy(vy * 3));
              ctx.strokeStyle = P.fg;
              ctx.globalAlpha = 0.25;
              ctx.setLineDash([4, 4]);
              ctx.lineWidth = 1.2;
              ctx.stroke();
              ctx.setLineDash([]);
              ctx.globalAlpha = 1;
            }
          });
        }
      } else {
        const re = tr / 2, im = Math.sqrt(-disc) / 2;
        $("#lE1").textContent = fmt(re) + "+" + fmt(im) + "i";
        $("#lE2").textContent = fmt(re) + "−" + fmt(im) + "i";
      }
      ctx.restore();

      $("#lDet").textContent = fmt(det);
      $("#lTr").textContent = fmt(tr);
      $("#lCond").textContent = sig2 > 1e-5 ? fmt(sig1 / sig2) : "∞ (singular)";
      $("#lReadout").innerHTML =
        "Singular values: σ₁ = <b>" + fmt(sig1) + "</b>   σ₂ = <b>" + fmt(sig2) +
        "</b>   det(A) = <b>" + fmt(det) + "</b>   tr(A) = <b>" + fmt(tr) + "</b>\n" +
        "Geometric interpretation: |det(A)| = σ₁σ₂ = area scaling factor of the unit circle.";
    }

    function tick() {
      if (state.anim && $(".tabpane[data-pane='linalg']").classList.contains("on")) {
        t += 0.024;
        draw();
      }
      raf = requestAnimationFrame(tick);
    }

    function init() {
      ["#m00", "#m01", "#m10", "#m11"].forEach(function (s) { $(s).addEventListener("input", draw); });
      $$("[data-mat]").forEach(function (b) {
        b.addEventListener("click", function () {
          const v = b.getAttribute("data-mat").split(",");
          $("#m00").value = v[0]; $("#m01").value = v[1];
          $("#m10").value = v[2]; $("#m11").value = v[3];
          draw();
        });
      });
      $$(".tabpane[data-pane='linalg'] [data-tg]").forEach(function (b) {
        b.addEventListener("click", function () {
          const k = b.getAttribute("data-tg");
          state[k] = !state[k];
          b.classList.toggle("on", state[k]);
          draw();
        });
      });
      window.addEventListener("resize", draw);
      draw();
      raf = requestAnimationFrame(tick);
      void raf;
    }
    return { init: init, draw: draw };
  })();

  /* ================================================= 7. FOURIER (NEW) */
  const Fourier = (function () {
    const cv = $("#fCanvas");
    const state = { wave: "square", n: 7, speed: 1.0 };
    let t = 0;

    function term(k) {
      if (state.wave === "square") {
        const m = 2 * k + 1;
        return { freq: m, amp: 4 / (Math.PI * m) };
      }
      if (state.wave === "saw") {
        const m = k + 1;
        return { freq: m, amp: (2 * (k % 2 ? -1 : 1)) / (Math.PI * m) };
      }
      const m = 2 * k + 1;
      return { freq: m, amp: (8 * (k % 2 ? -1 : 1)) / (Math.PI * Math.PI * m * m) };
    }

    function targetFn(phase) {
      const p = ((phase % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
      if (state.wave === "square") return p < Math.PI ? 1 : -1;
      if (state.wave === "saw") return 1 - p / Math.PI;
      if (p < Math.PI / 2) return (2 / Math.PI) * p;
      if (p < 1.5 * Math.PI) return 2 - (2 / Math.PI) * p;
      return -4 + (2 / Math.PI) * p;
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const { ctx, w, h } = g;
      ctx.fillStyle = P.bg;
      ctx.fillRect(0, 0, w, h);

      const cx = w * 0.24, cy = h * 0.37;
      const scale = Math.min(w * 0.135, h * 0.21);
      const waveX = w * 0.46, waveW = w * 0.49;

      // Subtle grid
      ctx.strokeStyle = P.grid;
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let x = 32; x < w; x += 32) { ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, h); }
      for (let y = 32; y < h; y += 32) { ctx.moveTo(0, y + 0.5); ctx.lineTo(w, y + 0.5); }
      ctx.stroke();

      // Axis
      ctx.strokeStyle = P.axis;
      ctx.beginPath();
      ctx.moveTo(waveX, cy); ctx.lineTo(waveX + waveW, cy);
      ctx.moveTo(waveX, cy - scale * 1.45); ctx.lineTo(waveX, cy + scale * 1.45);
      ctx.stroke();

      // Epicycles
      let x = cx, y = cy;
      let energy = 0;
      for (let k = 0; k < state.n; k++) {
        const tm = term(k);
        const r = Math.abs(tm.amp) * scale;
        const a = tm.freq * t + (tm.amp < 0 ? Math.PI : 0);
        const nx = x + r * Math.cos(a), ny = y - r * Math.sin(a);
        energy += 0.5 * tm.amp * tm.amp;

        ctx.beginPath();
        ctx.arc(x, y, r, 0, Math.PI * 2);
        ctx.strokeStyle = P.blue;
        ctx.globalAlpha = Math.max(0.14, 0.48 - k * 0.03);
        ctx.lineWidth = 1;
        ctx.stroke();
        ctx.globalAlpha = 1;

        ctx.beginPath();
        ctx.moveTo(x, y); ctx.lineTo(nx, ny);
        ctx.strokeStyle = k === 0 ? P.fg : P.blue;
        ctx.lineWidth = k === 0 ? 1.5 : 1.05;
        ctx.stroke();
        x = nx; y = ny;
      }

      // Connector
      ctx.save();
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      ctx.moveTo(x, y); ctx.lineTo(waveX, y);
      ctx.strokeStyle = P.red;
      ctx.stroke();
      ctx.restore();

      // Target wave (dashed)
      ctx.save();
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      for (let i = 0; i <= 220; i++) {
        const f = i / 220;
        const ph = t - f * 2 * Math.PI * 1.6;
        const px = waveX + f * waveW, py = cy - scale * targetFn(ph);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.faint;
      ctx.lineWidth = 1.2;
      ctx.stroke();
      ctx.restore();

      // Synthesized wave
      ctx.beginPath();
      for (let i = 0; i <= 260; i++) {
        const f = i / 260;
        const ph = t - f * 2 * Math.PI * 1.6;
        let s = 0;
        for (let k = 0; k < state.n; k++) {
          const tm = term(k);
          s += tm.amp * Math.sin(tm.freq * ph);
        }
        const px = waveX + f * waveW, py = cy - scale * s;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.red;
      ctx.lineWidth = 2.2;
      ctx.stroke();

      // Bottom frequency spectrum bar chart
      const specY = h - 22, specH = h * 0.2;
      const specX = 28, specW = w - 56;
      const bars = Math.min(state.n, 24);
      ctx.strokeStyle = P.axis;
      ctx.beginPath(); ctx.moveTo(specX, specY); ctx.lineTo(specX + specW, specY); ctx.stroke();
      const bw = Math.min(26, (specW - 10) / bars - 4);
      ctx.font = "9.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "center";
      for (let k = 0; k < bars; k++) {
        const tm = term(k);
        const bh = Math.min(specH, (Math.abs(tm.amp) / 1.35) * specH);
        const bx = specX + k * (bw + 5);
        ctx.fillStyle = P.green;
        ctx.globalAlpha = 0.7;
        ctx.fillRect(bx, specY - bh, bw, bh);
        ctx.globalAlpha = 1;
        if (bars <= 14 || k % 2 === 0) {
          ctx.fillStyle = P.faint;
          ctx.fillText(String(tm.freq) + "ω", bx + bw / 2, specY + 12);
        }
      }
      ctx.textAlign = "left";
      ctx.fillStyle = P.mute;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.fillText("Harmonic Amplitude Spectrum |cₖ|", specX, specY - specH - 9);

      const trueEnergy = state.wave === "square" ? 1.0 : state.wave === "saw" ? 1 / 3 : 1 / 3;
      const pct = Math.min(100, (energy / trueEnergy) * 100);
      $("#fReadout").innerHTML =
        "Waveform: <b>" + state.wave + "</b>    Harmonics N = <b>" + state.n + "</b>\n" +
        "Parseval energy captured: <b>" + pct.toFixed(2) + "%</b> of total L² signal energy";
    }

    function tick() {
      if ($(".tabpane[data-pane='fourier']").classList.contains("on")) {
        t += 0.025 * state.speed;
        draw();
      }
      requestAnimationFrame(tick);
    }

    function init() {
      $$("[data-wave]").forEach(function (b) {
        b.addEventListener("click", function () {
          $$("[data-wave]").forEach(function (x) { x.classList.remove("on"); });
          b.classList.add("on");
          state.wave = b.getAttribute("data-wave");
          draw();
        });
      });
      $("#fN").addEventListener("input", function (e) {
        state.n = +e.target.value;
        $("#fNV").textContent = state.n;
        draw();
      });
      $("#fSpd").addEventListener("input", function (e) {
        state.speed = +e.target.value / 10;
        $("#fSpdV").textContent = state.speed.toFixed(1) + "×";
      });
      window.addEventListener("resize", draw);
      draw();
      requestAnimationFrame(tick);
    }
    return { init: init, draw: draw };
  })();

  /* ============================================ 8. STOCHASTIC GBM (NEW) */
  const GBM = (function () {
    const cv = $("#gCanvas");
    const state = { r: 0.05, vol: 0.25, K: 100, M: 2000, anti: true };
    let samplePaths = [];
    let terminal = [];

    function simulate() {
      const steps = 64, dt = 1 / steps, sqdt = Math.sqrt(dt);
      const drift = (state.r - 0.5 * state.vol * state.vol) * dt;
      const volStep = state.vol * sqdt;

      samplePaths = [];
      for (let p = 0; p < 28; p++) {
        const path = [100];
        let S = 100;
        for (let i = 0; i < steps; i++) {
          S *= Math.exp(drift + volStep * randn());
          path.push(S);
        }
        samplePaths.push(path);
      }

      terminal = [];
      const half = state.anti ? Math.ceil(state.M / 2) : state.M;
      for (let i = 0; i < half; i++) {
        const z = randn();
        terminal.push(100 * Math.exp((state.r - 0.5 * state.vol * state.vol) + state.vol * z));
        if (state.anti) {
          terminal.push(100 * Math.exp((state.r - 0.5 * state.vol * state.vol) - state.vol * z));
        }
      }
    }

    function draw() {
      const g = setup(cv);
      const P = pal();
      const yMax = Math.min(340, Math.max(180, 100 * Math.exp(state.r + 2.4 * state.vol)));
      const p = plotFrame(g, { x0: 0, x1: 1, y0: 20, y1: yMax, padR: 92 });
      const ctx = g.ctx;

      // Sample paths
      samplePaths.forEach(function (path, idx) {
        ctx.beginPath();
        path.forEach(function (val, i) {
          const px = p.sx(i / (path.length - 1));
          const py = p.sy(Math.max(20, Math.min(yMax, val)));
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        });
        ctx.strokeStyle = idx % 3 === 0 ? P.blue : idx % 3 === 1 ? P.green : P.gold;
        ctx.globalAlpha = idx < 6 ? 0.72 : 0.28;
        ctx.lineWidth = idx < 6 ? 1.45 : 1;
        ctx.stroke();
      });
      ctx.globalAlpha = 1;

      // Strike horizontal line
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.beginPath();
      ctx.moveTo(p.padL, p.sy(state.K)); ctx.lineTo(p.padL + p.pw, p.sy(state.K));
      ctx.strokeStyle = P.faint;
      ctx.lineWidth = 1.2;
      ctx.stroke();

      // Analytical expectation E[S_t] = S_0 e^{rt}
      ctx.beginPath();
      for (let i = 0; i <= 50; i++) {
        const t = i / 50;
        const px = p.sx(t), py = p.sy(100 * Math.exp(state.r * t));
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = P.red;
      ctx.lineWidth = 2.2;
      ctx.stroke();
      ctx.restore();

      // Right-margin terminal histogram + exact lognormal density
      const hx0 = p.padL + p.pw + 6, hw = 78;
      const B = 24, counts = new Array(B).fill(0);
      terminal.forEach(function (val) {
        if (val < 20 || val > yMax) return;
        const k = Math.min(B - 1, Math.floor(((val - 20) / (yMax - 20)) * B));
        counts[k]++;
      });
      const cmx = Math.max.apply(null, counts) || 1;
      const dy = (yMax - 20) / B;
      for (let k = 0; k < B; k++) {
        const y0 = 20 + k * dy, y1 = y0 + dy;
        const bw = (counts[k] / cmx) * (hw - 4);
        ctx.fillStyle = P.red;
        ctx.globalAlpha = 0.24;
        ctx.fillRect(hx0, p.sy(y1), bw, Math.max(1, p.sy(y0) - p.sy(y1) - 1));
      }
      ctx.globalAlpha = 1;

      // Monte Carlo vs exact Black-Scholes Call Price
      const df = Math.exp(-state.r);
      let sumPay = 0, sumPay2 = 0;
      terminal.forEach(function (ST) {
        const pay = df * Math.max(0, ST - state.K);
        sumPay += pay; sumPay2 += pay * pay;
      });
      const mcPrice = sumPay / terminal.length;
      const mcSe = Math.sqrt(Math.max(0, sumPay2 / terminal.length - mcPrice * mcPrice) / terminal.length);

      const d1 = (Math.log(100 / state.K) + (state.r + 0.5 * state.vol * state.vol)) / state.vol;
      const d2 = d1 - state.vol;
      const bsCall = 100 * normCdf(d1) - state.K * df * normCdf(d2);

      $("#gReadout").innerHTML =
        "GBM: dS_t = r S_t dt + σ S_t dW_t   (S₀ = 100, K = " + state.K + ", T = 1 yr, M = " + terminal.length + ")\n" +
        "Monte Carlo Call ≈ <b>" + fmt(mcPrice) + " ± " + fmt(1.96 * mcSe) + "</b> (95% CI)     Exact Black–Scholes = <b>" + fmt(bsCall) + "</b>\n" +
        "Pricing error |MC − BS| = <b>" + fmt(Math.abs(mcPrice - bsCall)) + "</b>   Antithetic: <b>" + (state.anti ? "ON" : "OFF") + "</b>";
    }

    function init() {
      function upd() {
        state.r = +$("#gR").value / 100;
        state.vol = +$("#gVol").value / 100;
        state.K = +$("#gK").value;
        state.M = +$("#gM").value;
        $("#gRV").textContent = (state.r * 100).toFixed(1) + "%";
        $("#gVolV").textContent = Math.round(state.vol * 100) + "%";
        $("#gKV").textContent = state.K;
        $("#gMV").textContent = state.M;
        simulate(); draw();
      }
      ["#gR", "#gVol", "#gK", "#gM"].forEach(function (s) { $(s).addEventListener("input", upd); });
      $("#gAnti").addEventListener("click", function () {
        state.anti = !state.anti;
        $("#gAnti").classList.toggle("on", state.anti);
        simulate(); draw();
      });
      $("#gRun").addEventListener("click", function () { simulate(); draw(); });
      window.addEventListener("resize", draw);
      upd();
    }
    return { init: init, draw: draw };
  })();

  /* ---------------------------------------------------------- tabs */
  const TOOLS = {
    plot: Plot, riemann: Riemann, descent: Descent, option: Option,
    prob: Prob, linalg: LinAlg, fourier: Fourier, gbm: GBM
  };

  function init() {
    Object.keys(TOOLS).forEach(function (k) { TOOLS[k].init(); });

    $$("#labTabs .tab").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const key = btn.getAttribute("data-tab");
        $$("#labTabs .tab").forEach(function (b) {
          const on = b === btn;
          b.classList.toggle("on", on);
          b.setAttribute("aria-selected", on ? "true" : "false");
        });
        $$(".tabpane").forEach(function (p) {
          p.classList.toggle("on", p.getAttribute("data-pane") === key);
        });
        if (TOOLS[key]) setTimeout(function () { TOOLS[key].draw(); }, 20);
      });
    });

    document.addEventListener("themechange", function () {
      const active = $("#labTabs .tab.on");
      const key = active ? active.getAttribute("data-tab") : "plot";
      if (TOOLS[key]) TOOLS[key].draw();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
