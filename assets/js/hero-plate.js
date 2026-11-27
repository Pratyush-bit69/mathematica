/* =======================================================================
   MATHEMATICA — Interactive Frontispiece Mathematical Specimen Plate
   Four live geometric & stochastic plates drawn directly from Volumes I–IV.
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));

  const css = (name, fb) =>
    getComputedStyle(document.documentElement).getPropertyValue(name).trim() || fb;

  function initPlate() {
    const cv = $("#heroPlate");
    if (!cv) return;

    const slider = $("#plateParam");
    const paramLabel = $("#plateParamLabel");
    const paramVal = $("#plateParamVal");
    const eqOverlay = $("#plateEq");
    const caption = $("#plateCaption");
    const chLink = $("#plateLink");

    const PLATES = {
      fourier: {
        label: "Harmonics N",
        min: 1, max: 13, step: 1, val: 5,
        fmt: (v) => String(v),
        eq: (v) => "f(t) = (4/π) ∑ sin((2k+1)t)/(2k+1)   [k = 0…" + (v - 1) + "]",
        cap: "Plate II · Fourier Epicycles & Orthogonal Harmonics",
        href: "reader.html#ch13",
        linkText: "Ch. 13 · Harmonics →"
      },
      roots: {
        label: "Order n",
        min: 3, max: 18, step: 1, val: 12,
        fmt: (v) => String(v),
        eq: (v) => "zₖ = exp(i·2πk/" + v + "),   k = 0,…," + (v - 1),
        cap: "Plate I · Complex Roots of Unity & Complete Chord Web",
        href: "reader.html#ch2",
        linkText: "Ch. 2 · Complex Plane →"
      },
      svd: {
        label: "Shear s",
        min: 0, max: 20, step: 1, val: 11,
        fmt: (v) => (v / 10).toFixed(1),
        eq: (v) => "A = UΣVᵀ · singular stretch of unit circle ‖x‖₂ = 1",
        cap: "Plate III · SVD Unit-Circle Deformation & Principal Axes",
        href: "reader.html#ch14",
        linkText: "Ch. 14 · Spectral SVD →"
      },
      gbm: {
        label: "Vol σ",
        min: 10, max: 60, step: 2, val: 28,
        fmt: (v) => v + "%",
        eq: (v) => "dSₜ = μSₜ dt + " + (v / 100).toFixed(2) + " Sₜ dWₜ",
        cap: "Plate IV · Geometric Brownian Motion & Lognormal Fan",
        href: "reader.html#ch17",
        linkText: "Ch. 17 · Itô Calculus →"
      }
    };

    let mode = "fourier";
    let param = PLATES[mode].val;
    let t = 0;
    let hoverPt = null;
    const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    // Pre-generate deterministic standard normal increments for crisp, flicker-free GBM paths
    const GBM_PATHS = 16;
    const GBM_STEPS = 96;
    const normals = [];
    let seed = 421337;
    function rand() {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      return seed / 4294967296;
    }
    for (let p = 0; p < GBM_PATHS; p++) {
      const row = [];
      for (let i = 0; i < GBM_STEPS; i++) {
        const u1 = Math.max(1e-7, rand());
        const u2 = rand();
        row.push(Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2));
      }
      normals.push(row);
    }

    function palette() {
      return {
        bg: css("--plot-bg", "#fcfaf4"),
        grid: css("--plot-grid", "rgba(22,24,31,0.08)"),
        axis: css("--plot-axis", "rgba(22,24,31,0.4)"),
        fg: css("--fg", "#14161c"),
        mute: css("--fg-mute", "#5d6473"),
        faint: css("--fg-faint", "#848b99"),
        red: css("--accent", "#b33224"),
        blue: css("--accent-2", "#1b4d7e"),
        green: css("--accent-3", "#1d6b59"),
        gold: css("--accent-4", "#8f6315")
      };
    }

    function setupCanvas() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = cv.clientWidth || 540;
      const h = cv.clientHeight || 310;
      if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) {
        cv.width = Math.round(w * dpr);
        cv.height = Math.round(h * dpr);
      }
      const ctx = cv.getContext("2d");
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      return { ctx: ctx, w: w, h: h };
    }

    function drawGrid(ctx, w, h, pal, step) {
      ctx.fillStyle = pal.bg;
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = pal.grid;
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let x = step; x < w; x += step) {
        const px = Math.round(x) + 0.5;
        ctx.moveTo(px, 0); ctx.lineTo(px, h);
      }
      for (let y = step; y < h; y += step) {
        const py = Math.round(y) + 0.5;
        ctx.moveTo(0, py); ctx.lineTo(w, py);
      }
      ctx.stroke();
    }

    /* ---- Plate II: Fourier Epicycle Wheel + Square Wave ---- */
    function drawFourier(ctx, w, h, pal) {
      drawGrid(ctx, w, h, pal, 28);
      const N = param;
      const cx = w * 0.25;
      const cy = h * 0.53;
      const baseR = Math.min(w * 0.16, h * 0.30);
      const waveLeft = w * 0.48;
      const waveW = w * 0.47;

      // Axes for wave
      ctx.strokeStyle = pal.axis;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(waveLeft, cy); ctx.lineTo(waveLeft + waveW, cy);
      ctx.moveTo(waveLeft, cy - baseR * 1.35); ctx.lineTo(waveLeft, cy + baseR * 1.35);
      ctx.stroke();

      // Exact square-wave reference (dashed)
      ctx.save();
      ctx.strokeStyle = pal.faint;
      ctx.lineWidth = 1;
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      const sqAmp = baseR * (Math.PI / 4);
      for (let i = 0; i <= 180; i++) {
        const frac = i / 180;
        const phase = t - frac * Math.PI * 2.2;
        const s = Math.sin(phase) >= 0 ? -sqAmp : sqAmp;
        const px = waveLeft + frac * waveW;
        const py = cy + s;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      ctx.restore();

      // Epicycles
      let x = cx, y = cy;
      for (let k = 0; k < N; k++) {
        const n = 2 * k + 1;
        const r = baseR * (1 / n);
        const angle = n * t;
        const nx = x + r * Math.cos(angle);
        const ny = y - r * Math.sin(angle);

        ctx.beginPath();
        ctx.arc(x, y, r, 0, Math.PI * 2);
        ctx.strokeStyle = k === 0 ? pal.blue : pal.grid;
        ctx.lineWidth = k === 0 ? 1.25 : 1;
        if (k > 0) ctx.strokeStyle = pal.axis;
        ctx.globalAlpha = k === 0 ? 0.55 : Math.max(0.18, 0.5 - k * 0.04);
        ctx.stroke();
        ctx.globalAlpha = 1;

        ctx.beginPath();
        ctx.moveTo(x, y); ctx.lineTo(nx, ny);
        ctx.strokeStyle = k === 0 ? pal.fg : pal.blue;
        ctx.lineWidth = k === 0 ? 1.5 : 1.1;
        ctx.stroke();

        x = nx; y = ny;
      }

      // Projection connector line to wave
      ctx.save();
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      ctx.moveTo(x, y); ctx.lineTo(waveLeft, y);
      ctx.strokeStyle = pal.red;
      ctx.lineWidth = 1.1;
      ctx.stroke();
      ctx.restore();

      // Synthesized waveform with luminous gradient fill & optical bloom
      const wavePts = [];
      for (let i = 0; i <= 220; i++) {
        const frac = i / 220;
        const phase = t - frac * Math.PI * 2.2;
        let sum = 0;
        for (let k = 0; k < N; k++) {
          const n = 2 * k + 1;
          sum += Math.sin(n * phase) / n;
        }
        wavePts.push([waveLeft + frac * waveW, cy - baseR * sum]);
      }

      // Soft subtle area wash under waveform (crisp, zero blurry smudge)
      ctx.save();
      const waveGrad = ctx.createLinearGradient(0, cy - baseR, 0, cy + baseR);
      waveGrad.addColorStop(0, pal.red + "20");
      waveGrad.addColorStop(0.5, pal.red + "03");
      waveGrad.addColorStop(1, pal.blue + "18");
      ctx.beginPath();
      ctx.moveTo(waveLeft, cy);
      wavePts.forEach(function (pt) { ctx.lineTo(pt[0], pt[1]); });
      ctx.lineTo(waveLeft + waveW, cy);
      ctx.closePath();
      ctx.fillStyle = waveGrad;
      ctx.fill();

      // Razor-crisp synthesized curve
      ctx.beginPath();
      wavePts.forEach(function (pt, i) { if (i === 0) ctx.moveTo(pt[0], pt[1]); else ctx.lineTo(pt[0], pt[1]); });
      ctx.strokeStyle = pal.red;
      ctx.lineWidth = 2.0;
      ctx.lineJoin = "round";
      ctx.stroke();
      ctx.restore();

      // Interactive pointer crosshair scrub along the waveform
      if (hoverPt && hoverPt.x >= waveLeft && hoverPt.x <= waveLeft + waveW) {
        const idx = Math.max(0, Math.min(wavePts.length - 1, Math.round(((hoverPt.x - waveLeft) / waveW) * (wavePts.length - 1))));
        const hp = wavePts[idx];
        ctx.save();
        ctx.strokeStyle = pal.gold;
        ctx.setLineDash([2, 3]);
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(hp[0], cy - baseR * 1.3); ctx.lineTo(hp[0], cy + baseR * 1.3);
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.beginPath();
        ctx.arc(hp[0], hp[1], 4, 0, Math.PI * 2);
        ctx.fillStyle = pal.gold;
        ctx.fill();
        ctx.fillStyle = pal.fg;
        ctx.font = "10px 'JetBrains Mono', monospace";
        ctx.textAlign = hp[0] > waveLeft + waveW * 0.72 ? "right" : "left";
        const amp = ((cy - hp[1]) / baseR).toFixed(2);
        ctx.fillText("f = " + amp, hp[0] + (hp[0] > waveLeft + waveW * 0.72 ? -8 : 8), hp[1] - 8);
        ctx.restore();
      }

      // Crisp stylus points
      ctx.beginPath();
      ctx.arc(x, y, 4, 0, Math.PI * 2);
      ctx.fillStyle = pal.red;
      ctx.fill();
      ctx.beginPath();
      ctx.arc(waveLeft, y, 4, 0, Math.PI * 2);
      ctx.fillStyle = pal.red;
      ctx.fill();

      // Telemetry bottom-right
      ctx.fillStyle = pal.mute;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText("max harmonic: " + (2 * N - 1) + "ω · Gibbs ≈ 8.95%", w - 14, h - 12);
    }

    /* ---- Plate I: n-th Roots of Unity & Complete Chord Web ---- */
    function drawRoots(ctx, w, h, pal) {
      drawGrid(ctx, w, h, pal, 28);
      const n = param;
      const cx = w * 0.5;
      const cy = h * 0.54;
      const R = Math.min(w * 0.34, h * 0.37);

      // Real & Imaginary axes
      ctx.strokeStyle = pal.axis;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(cx - R * 1.38, cy); ctx.lineTo(cx + R * 1.38, cy);
      ctx.moveTo(cx, cy - R * 1.24); ctx.lineTo(cx, cy + R * 1.24);
      ctx.stroke();

      ctx.fillStyle = pal.faint;
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.textAlign = "left";
      ctx.fillText("Re(z)", cx + R * 1.15, cy - 6);
      ctx.fillText("Im(z)", cx + 6, cy - R * 1.1);

      // Unit circle
      ctx.beginPath();
      ctx.arc(cx, cy, R, 0, Math.PI * 2);
      ctx.strokeStyle = pal.blue;
      ctx.lineWidth = 1.4;
      ctx.stroke();

      const pts = [];
      const rot = reduced ? 0 : t * 0.14;
      for (let k = 0; k < n; k++) {
        const a = (2 * Math.PI * k) / n + rot;
        pts.push({ x: cx + R * Math.cos(a), y: cy - R * Math.sin(a), a: (2 * Math.PI * k) / n, k: k });
      }

      // All chords (complete graph K_n)
      ctx.strokeStyle = pal.blue;
      ctx.globalAlpha = n > 12 ? 0.14 : 0.22;
      ctx.lineWidth = 0.9;
      ctx.beginPath();
      for (let i = 0; i < n; i++) {
        for (let j = i + 1; j < n; j++) {
          ctx.moveTo(pts[i].x, pts[i].y);
          ctx.lineTo(pts[j].x, pts[j].y);
        }
      }
      ctx.stroke();
      ctx.globalAlpha = 1;

      // Perimeter n-gon
      ctx.beginPath();
      pts.forEach(function (p, i) { if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y); });
      ctx.closePath();
      ctx.strokeStyle = pal.fg;
      ctx.lineWidth = 1.4;
      ctx.stroke();

      // Find hovered root
      let near = 0;
      if (hoverPt) {
        let best = Infinity;
        pts.forEach(function (p, i) {
          const d = Math.hypot(p.x - hoverPt.x, p.y - hoverPt.y);
          if (d < best) { best = d; near = i; }
        });
      }

      // Draw root vertices
      pts.forEach(function (p, i) {
        ctx.beginPath();
        ctx.arc(p.x, p.y, i === near ? 5.5 : 3.6, 0, Math.PI * 2);
        ctx.fillStyle = i === near ? pal.red : pal.gold;
        ctx.fill();
        ctx.strokeStyle = pal.bg;
        ctx.lineWidth = 1.4;
        ctx.stroke();
      });

      const active = pts[near];
      const deg = Math.round((360 * active.k) / n);
      ctx.fillStyle = pal.mute;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(
        "ω^" + active.k + " = " + Math.cos(active.a).toFixed(2) +
        (Math.sin(active.a) >= 0 ? "+" : "") + Math.sin(active.a).toFixed(2) +
        "i (" + deg + "°) · ∑ω^k = 0",
        w - 14, h - 12
      );
    }

    /* ---- Plate III: Spectral SVD Unit-Circle → Singular Ellipse ---- */
    function drawSVD(ctx, w, h, pal) {
      drawGrid(ctx, w, h, pal, 28);
      const s = param / 10;
      const phi = reduced ? 0.55 : 0.4 + 0.35 * Math.sin(t * 0.45);
      // Construct A = R(phi) * [[1.45, s], [0, 0.72]]
      const c = Math.cos(phi), sn = Math.sin(phi);
      const a00 = c * 1.45, a01 = c * s - sn * 0.72;
      const a10 = sn * 1.45, a11 = sn * s + c * 0.72;

      const cx = w * 0.5;
      const cy = h * 0.56;
      const sc = Math.min(w, h) * 0.21;

      // Transformed lattice lines
      ctx.strokeStyle = pal.blue;
      ctx.globalAlpha = 0.16;
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let g = -3; g <= 3; g++) {
        // vertical x = g*0.5
        const x = g * 0.5;
        ctx.moveTo(cx + (a00 * x + a01 * -2) * sc, cy - (a10 * x + a11 * -2) * sc);
        ctx.lineTo(cx + (a00 * x + a01 * 2) * sc, cy - (a10 * x + a11 * 2) * sc);
        // horizontal y = g*0.5
        const y = g * 0.5;
        ctx.moveTo(cx + (a00 * -2 + a01 * y) * sc, cy - (a10 * -2 + a11 * y) * sc);
        ctx.lineTo(cx + (a00 * 2 + a01 * y) * sc, cy - (a10 * 2 + a11 * y) * sc);
      }
      ctx.stroke();
      ctx.globalAlpha = 1;

      // Unit circle (dashed reference)
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.beginPath();
      ctx.arc(cx, cy, sc, 0, Math.PI * 2);
      ctx.strokeStyle = pal.axis;
      ctx.lineWidth = 1.3;
      ctx.stroke();
      ctx.restore();

      // Transformed ellipse A(unit circle)
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const th = (i / 160) * Math.PI * 2;
        const ux = Math.cos(th), uy = Math.sin(th);
        const px = cx + (a00 * ux + a01 * uy) * sc;
        const py = cy - (a10 * ux + a11 * uy) * sc;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.closePath();
      ctx.fillStyle = pal.blue;
      ctx.globalAlpha = 0.08;
      ctx.fill();
      ctx.globalAlpha = 1;
      ctx.strokeStyle = pal.blue;
      ctx.lineWidth = 2;
      ctx.stroke();

      // Compute exact 2x2 SVD via A*A^T eigen-decomposition
      const b00 = a00 * a00 + a01 * a01;
      const b01 = a00 * a10 + a01 * a11;
      const b11 = a10 * a10 + a11 * a11;
      const tr = b00 + b11;
      const disc = Math.sqrt(Math.max(0, (b00 - b11) * (b00 - b11) + 4 * b01 * b01));
      const sig1 = Math.sqrt(Math.max(0, (tr + disc) / 2));
      const sig2 = Math.sqrt(Math.max(0, (tr - disc) / 2));
      const ang1 = 0.5 * Math.atan2(2 * b01, b00 - b11);
      const u1x = Math.cos(ang1), u1y = Math.sin(ang1);
      const u2x = -u1y, u2y = u1x;

      function arrow(vx, vy, color, label) {
        const ex = cx + vx * sc, ey = cy - vy * sc;
        ctx.beginPath();
        ctx.moveTo(cx, cy); ctx.lineTo(ex, ey);
        ctx.strokeStyle = color;
        ctx.lineWidth = 2.2;
        ctx.stroke();
        const a = Math.atan2(ey - cy, ex - cx);
        ctx.beginPath();
        ctx.moveTo(ex, ey);
        ctx.lineTo(ex - 8 * Math.cos(a - 0.38), ey - 8 * Math.sin(a - 0.38));
        ctx.lineTo(ex - 8 * Math.cos(a + 0.38), ey - 8 * Math.sin(a + 0.38));
        ctx.closePath();
        ctx.fillStyle = color;
        ctx.fill();
        ctx.font = "11px 'JetBrains Mono', monospace";
        ctx.textAlign = ex >= cx ? "left" : "right";
        const lx = ex >= cx ? ex + 7 : ex - 7;
        const ly = Math.max(46, ey + (ey < cy ? 4 : 12));
        ctx.fillText(label, lx, ly);
      }

      arrow(u1x * sig1, u1y * sig1, pal.red, "σ₁u₁");
      arrow(u2x * sig2, u2y * sig2, pal.green, "σ₂u₂");

      ctx.fillStyle = pal.mute;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(
        "σ₁=" + sig1.toFixed(2) + "  σ₂=" + sig2.toFixed(2) +
        "  κ(A)=" + (sig1 / Math.max(0.01, sig2)).toFixed(2) +
        "  det=" + (a00 * a11 - a01 * a10).toFixed(2),
        w - 14, h - 12
      );
    }

    /* ---- Plate IV: Stochastic Geometric Brownian Motion & Lognormal Fan ---- */
    function drawGBM(ctx, w, h, pal) {
      drawGrid(ctx, w, h, pal, 28);
      const sigma = param / 100;
      const mu = 0.08;
      const T = 1.0;
      const dt = T / GBM_STEPS;
      const padL = 34, padR = 76, padT = 40, padB = 30;
      const plotW = w - padL - padR;
      const plotH = h - padT - padB;
      const yMin = 30, yMax = 240;
      const sx = (f) => padL + f * plotW;
      const sy = (val) => padT + plotH - ((val - yMin) / (yMax - yMin)) * plotH;

      // Axes
      ctx.strokeStyle = pal.axis;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(padL, padT); ctx.lineTo(padL, padT + plotH); ctx.lineTo(padL + plotW, padT + plotH);
      ctx.stroke();

      // 1-sigma lognormal quantile envelope
      ctx.beginPath();
      for (let i = 0; i <= GBM_STEPS; i++) {
        const ti = i * dt;
        const hi = 100 * Math.exp((mu - 0.5 * sigma * sigma) * ti + 1.5 * sigma * Math.sqrt(ti));
        const px = sx(i / GBM_STEPS), py = sy(Math.min(yMax, hi));
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      for (let i = GBM_STEPS; i >= 0; i--) {
        const ti = i * dt;
        const lo = 100 * Math.exp((mu - 0.5 * sigma * sigma) * ti - 1.5 * sigma * Math.sqrt(ti));
        ctx.lineTo(sx(i / GBM_STEPS), sy(Math.max(yMin, lo)));
      }
      ctx.closePath();
      ctx.fillStyle = pal.blue;
      ctx.globalAlpha = 0.07;
      ctx.fill();
      ctx.globalAlpha = 1;

      // Simulated GBM paths
      const visibleSteps = reduced ? GBM_STEPS : Math.max(20, Math.min(GBM_STEPS, Math.round(GBM_STEPS * (0.4 + 0.6 * (0.5 + 0.5 * Math.sin(t * 0.55 - 0.6))))));
      for (let p = 0; p < GBM_PATHS; p++) {
        ctx.beginPath();
        let S = 100;
        ctx.moveTo(sx(0), sy(S));
        for (let i = 1; i <= GBM_STEPS; i++) {
          const z = normals[p][i - 1];
          S *= Math.exp((mu - 0.5 * sigma * sigma) * dt + sigma * Math.sqrt(dt) * z);
          ctx.lineTo(sx(i / GBM_STEPS), sy(Math.max(yMin, Math.min(yMax, S))));
        }
        ctx.strokeStyle = p % 3 === 0 ? pal.blue : p % 3 === 1 ? pal.green : pal.gold;
        ctx.globalAlpha = p < 4 ? 0.72 : 0.32;
        ctx.lineWidth = p < 4 ? 1.45 : 1.0;
        ctx.stroke();
      }
      ctx.globalAlpha = 1;

      // Analytical expected drift E[S_t] = S_0 exp(mu*t)
      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.beginPath();
      for (let i = 0; i <= 60; i++) {
        const ti = (i / 60) * T;
        const px = sx(i / 60), py = sy(100 * Math.exp(mu * ti));
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.strokeStyle = pal.red;
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.restore();

      // Terminal lognormal density curve in right margin
      const mLog = Math.log(100) + (mu - 0.5 * sigma * sigma) * T;
      const sLog = sigma * Math.sqrt(T);
      const densX0 = padL + plotW + 6;
      const densW = padR - 14;
      let maxD = 0;
      const densPts = [];
      for (let i = 0; i <= 80; i++) {
        const val = yMin + (yMax - yMin) * (i / 80);
        const u = (Math.log(val) - mLog) / sLog;
        const d = Math.exp(-0.5 * u * u) / (val * sLog * Math.sqrt(2 * Math.PI));
        if (d > maxD) maxD = d;
        densPts.push([val, d]);
      }
      ctx.beginPath();
      ctx.moveTo(densX0, sy(yMin));
      densPts.forEach(function (pt) {
        ctx.lineTo(densX0 + (pt[1] / (maxD || 1)) * densW, sy(pt[0]));
      });
      ctx.lineTo(densX0, sy(yMax));
      ctx.closePath();
      ctx.fillStyle = pal.red;
      ctx.globalAlpha = 0.14;
      ctx.fill();
      ctx.globalAlpha = 1;
      ctx.strokeStyle = pal.red;
      ctx.lineWidth = 1.5;
      ctx.stroke();

      ctx.fillStyle = pal.mute;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(
        "E[S₁]=" + (100 * Math.exp(mu)).toFixed(1) +
        " · Med=" + (100 * Math.exp(mu - 0.5 * sigma * sigma)).toFixed(1) +
        " · (dWₜ)² = dt",
        w - 14, h - 10
      );
      void visibleSteps;
    }

    function render() {
      const { ctx, w, h } = setupCanvas();
      const pal = palette();
      if (mode === "fourier") drawFourier(ctx, w, h, pal);
      else if (mode === "roots") drawRoots(ctx, w, h, pal);
      else if (mode === "svd") drawSVD(ctx, w, h, pal);
      else drawGBM(ctx, w, h, pal);
    }

    function syncUI() {
      const cfg = PLATES[mode];
      slider.min = cfg.min;
      slider.max = cfg.max;
      slider.step = cfg.step;
      slider.value = param;
      paramLabel.textContent = cfg.label;
      paramVal.textContent = cfg.fmt(param);
      eqOverlay.textContent = cfg.eq(param);
      caption.textContent = cfg.cap;
      chLink.href = cfg.href;
      chLink.textContent = cfg.linkText;
    }

    $$("[data-plate]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        mode = btn.getAttribute("data-plate");
        param = PLATES[mode].val;
        $$("[data-plate]").forEach(function (b) {
          const on = b === btn;
          b.classList.toggle("on", on);
          b.setAttribute("aria-selected", on ? "true" : "false");
        });
        syncUI();
        render();
      });
    });

    slider.addEventListener("input", function () {
      param = parseFloat(slider.value);
      syncUI();
      render();
    });

    cv.addEventListener("pointermove", function (e) {
      const r = cv.getBoundingClientRect();
      hoverPt = { x: e.clientX - r.left, y: e.clientY - r.top };
      if (reduced) render();
    });
    cv.addEventListener("pointerleave", function () { hoverPt = null; });

    document.addEventListener("themechange", render);
    window.addEventListener("resize", render);

    syncUI();
    render();

    if (!reduced) {
      let last = performance.now();
      (function loop(now) {
        const dt = Math.min(0.05, (now - last) / 1000);
        last = now;
        if (mode === "fourier" || mode === "roots" || mode === "svd") {
          t += dt * 1.15;
          render();
        }
        requestAnimationFrame(loop);
      })(last);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initPlate);
  else initPlate();
})();
