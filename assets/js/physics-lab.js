/* =======================================================================
   PHYSICA — 8 Live Interactive Physics Laboratory Instruments
   Projectile & Drag · Kepler & GR Orbits · RLC Oscillator · Wave Optics
   Electrostatics · Minkowski Relativity · Quantum Explorer · Thermo/StatMech
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const M = window.Mathematica || window.ESBF || {};

  function css(v) {
    return getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  }

  function prepCanvas(canvas) {
    const r = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(300, Math.round(r.width || 720));
    const h = Math.max(240, Math.round(r.height || 460));
    if (canvas.width !== w * dpr || canvas.height !== h * dpr) {
      canvas.width = w * dpr;
      canvas.height = h * dpr;
    }
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = css("--plot-bg") || "#fcfaf4";
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = css("--plot-grid") || "rgba(22,24,31,0.08)";
    ctx.lineWidth = 1;
    for (let x = 40; x < w; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 40; y < h; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
    return { ctx, w, h, c1: css("--phys") || "#1b4d7e", c2: css("--accent") || "#b33224", c3: css("--accent-3") || "#1d6b59", c4: css("--accent-4") || "#8f6315", axis: css("--plot-axis") || "rgba(22,24,31,0.45)", fg: css("--fg") || "#14161c", mute: css("--fg-mute") || "#5d6473" };
  }

  function setReadout(el, items) {
    if (!el) return;
    el.innerHTML = items.map(function (it) {
      return "<div><span>" + it[0] + "</span><b>" + it[1] + "</b></div>";
    }).join("");
    if (M.renderMathIn) M.renderMathIn(el);
  }

  let activeTab = "projectile";
  let tAnim = 0;

  /* -------------------------------------------------- 1. PROJECTILE & DRAG */
  let prG = 9.81;
  function drawProjectile() {
    const cv = $("#prCanvas"); if (!cv) return;
    const g = prepCanvas(cv);
    const { ctx, w, h, c1, c2, c3, axis, fg } = g;
    const ang = parseFloat($("#prAng").value) * Math.PI / 180;
    const v0 = parseFloat($("#prV0").value);
    const k = parseFloat($("#prDrag").value);
    $("#prAngV").textContent = $("#prAng").value + "°";
    $("#prV0V").textContent = v0 + " m/s";
    $("#prDragV").textContent = k.toFixed(3);

    // Simulate vacuum and quadratic drag trajectories
    const vx0 = v0 * Math.cos(ang), vy0 = v0 * Math.sin(ang);
    const tVac = (2 * vy0) / prG;
    const rangeVac = vx0 * tVac;
    const hMaxVac = (vy0 * vy0) / (2 * prG);

    const dragPts = [{ x: 0, y: 0, e: 0.5 * v0 * v0 }];
    let x = 0, y = 0, vx = vx0, vy = vy0, dt = 0.02, tD = 0, hMaxDrag = 0;
    for (let i = 0; i < 4000; i++) {
      const sp = Math.hypot(vx, vy);
      const ax = -k * sp * vx;
      const ay = -prG - k * sp * vy;
      vx += ax * dt; vy += ay * dt;
      x += vx * dt; y += vy * dt;
      tD += dt;
      if (y > hMaxDrag) hMaxDrag = y;
      if (y < 0) break;
      dragPts.push({ x, y, e: 0.5 * (vx * vx + vy * vy) + prG * y });
    }

    const maxX = Math.max(rangeVac, x, 20) * 1.12;
    const maxY = Math.max(hMaxVac, 10) * 1.28;
    const padL = 46, padB = 42, pw = w - 70, ph = h - 75;
    const sx = (px) => padL + (px / maxX) * pw;
    const sy = (py) => (h - padB) - (py / maxY) * ph;

    // Ground axis
    ctx.strokeStyle = axis; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(padL, h - padB); ctx.lineTo(w - 20, h - padB); ctx.stroke();

    // Vacuum dashed parabola
    ctx.strokeStyle = c1; ctx.lineWidth = 2.2; ctx.setLineDash([6, 4]);
    ctx.beginPath();
    for (let i = 0; i <= 120; i++) {
      const t = (i / 120) * tVac;
      const px = sx(vx0 * t), py = sy(vy0 * t - 0.5 * prG * t * t);
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);

    // Drag solid curve
    ctx.strokeStyle = c2; ctx.lineWidth = 2.8;
    ctx.beginPath();
    dragPts.forEach((p, i) => { if (i === 0) ctx.moveTo(sx(p.x), sy(p.y)); else ctx.lineTo(sx(p.x), sy(p.y)); });
    ctx.stroke();

    // Animated projectile dot
    const idx = Math.floor((tAnim * 45) % dragPts.length);
    const cur = dragPts[idx];
    ctx.fillStyle = c2;
    ctx.beginPath(); ctx.arc(sx(cur.x), sy(cur.y), 6, 0, Math.PI * 2); ctx.fill();

    // Labels
    ctx.fillStyle = fg; ctx.font = "600 12px Inter, sans-serif";
    ctx.fillText("Dashed: Ideal Vacuum   |   Solid: Quadratic Drag", padL, 24);
    ctx.fillStyle = c3;
    ctx.fillText("Mechanical Energy Retained: " + Math.round((cur.e / (0.5 * v0 * v0)) * 100) + "%", padL, 42);

    setReadout($("#prReadout"), [
      ["Vacuum Range", rangeVac.toFixed(1) + " m"],
      ["Drag Range", x.toFixed(1) + " m"],
      ["Max Altitude", hMaxDrag.toFixed(1) + " m"],
      ["Flight Time", tD.toFixed(2) + " s"]
    ]);
  }

  /* -------------------------------------------------- 2. KEPLER & GR ORBITS */
  let orbState = { x: 1.0, y: 0, vx: 0, vy: 1.15, trail: [] };
  function resetOrbit() {
    const vRatio = parseFloat($("#orbVel").value);
    orbState = { x: 1.0, y: 0, vx: 0, vy: vRatio, trail: [] };
  }
  function drawOrbits() {
    const cv = $("#orbCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, c4, fg } = prepCanvas(cv);
    const vRatio = parseFloat($("#orbVel").value);
    const alphaGR = parseFloat($("#orbGr").value);
    $("#orbVelV").textContent = vRatio.toFixed(2);
    $("#orbGrV").textContent = alphaGR.toFixed(3);

    // Step velocity-Verlet orbital integration
    const L = orbState.x * orbState.vy - orbState.y * orbState.vx;
    const dt = 0.012;
    for (let s = 0; s < 3; s++) {
      const r2 = orbState.x * orbState.x + orbState.y * orbState.y;
      const r = Math.max(0.18, Math.sqrt(r2));
      const fMag = -1 / (r2 * r) - (3 * alphaGR * L * L) / (r2 * r2 * r);
      orbState.vx += fMag * orbState.x * dt;
      orbState.vy += fMag * orbState.y * dt;
      orbState.x += orbState.vx * dt;
      orbState.y += orbState.vy * dt;
      if (r > 6.5) resetOrbit();
    }
    orbState.trail.push([orbState.x, orbState.y]);
    if (orbState.trail.length > 480) orbState.trail.shift();

    // Left panel: Orbit; Right panel: Effective Potential V_eff(r)
    const cx = w * 0.34, cy = h * 0.5, scale = Math.min(w, h) * 0.145;

    ctx.strokeStyle = c1; ctx.lineWidth = 1.8;
    ctx.beginPath();
    orbState.trail.forEach((pt, i) => {
      const px = cx + pt[0] * scale, py = cy - pt[1] * scale;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    });
    ctx.stroke();

    // Star at focus
    ctx.fillStyle = c4;
    ctx.beginPath(); ctx.arc(cx, cy, 10, 0, Math.PI * 2); ctx.fill();
    // Planet
    ctx.fillStyle = c2;
    ctx.beginPath(); ctx.arc(cx + orbState.x * scale, cy - orbState.y * scale, 6, 0, Math.PI * 2); ctx.fill();

    // V_eff plot on right third
    const vx0 = w * 0.64, vw = w * 0.31, vy0 = h * 0.58;
    ctx.strokeStyle = fg; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(vx0, vy0); ctx.lineTo(vx0 + vw, vy0); ctx.stroke();
    ctx.strokeStyle = c3; ctx.lineWidth = 2.2;
    ctx.beginPath();
    for (let i = 1; i <= 100; i++) {
      const r = 0.25 + (i / 100) * 3.0;
      const veff = -1 / r + (L * L) / (2 * r * r) - (alphaGR * L * L) / (r * r * r);
      const px = vx0 + (i / 100) * vw;
      const py = Math.max(25, Math.min(h - 25, vy0 - veff * 75));
      if (i === 1) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
    ctx.fillStyle = fg; ctx.font = "600 11.5px Inter, sans-serif";
    ctx.fillText("Effective Potential V_eff(r)", vx0, 26);

    const rNow = Math.hypot(orbState.x, orbState.y);
    const E = 0.5 * (orbState.vx * orbState.vx + orbState.vy * orbState.vy) - 1 / rNow;
    const eApprox = Math.sqrt(Math.max(0, 1 + 2 * E * L * L));
    setReadout($("#orbReadout"), [
      ["Radius r", rNow.toFixed(2) + " AU"],
      ["Eccentricity e", eApprox.toFixed(3)],
      ["Regime", E < 0 ? "Bound Ellipse" : "Unbound Escape"],
      ["GR Precession", alphaGR > 0 ? "Active (Rosette)" : "Newtonian Closed"]
    ]);
  }

  /* -------------------------------------------------- 3. RLC & OSCILLATOR */
  function drawOscillator() {
    const cv = $("#oscCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, axis, fg } = prepCanvas(cv);
    const w0 = parseFloat($("#oscW0").value);
    const zeta = parseFloat($("#oscZeta").value);
    const wd = parseFloat($("#oscWd").value);
    $("#oscW0V").textContent = w0.toFixed(1) + " rad/s";
    $("#oscZetaV").textContent = zeta.toFixed(2);
    $("#oscWdV").textContent = wd.toFixed(1) + " rad/s";

    // Left: Resonance Curve A(w); Right: Time Waveform
    const split = w * 0.48;
    const base1 = h * 0.80, scaleH = h * 0.58;
    ctx.strokeStyle = axis;
    ctx.beginPath(); ctx.moveTo(30, base1); ctx.lineTo(split - 20, base1); ctx.stroke();

    const maxA = 1 / Math.max(0.05, 2 * zeta);
    ctx.strokeStyle = c1; ctx.lineWidth = 2.4;
    ctx.beginPath();
    for (let i = 0; i <= 140; i++) {
      const ww = 0.2 + (i / 140) * 7.3;
      const amp = (w0 * w0) / Math.hypot(w0 * w0 - ww * ww, 2 * zeta * w0 * ww);
      const px = 30 + (i / 140) * (split - 50);
      const py = base1 - Math.min(1.05, amp / Math.max(3, maxA)) * scaleH;
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();

    const ampCur = (w0 * w0) / Math.hypot(w0 * w0 - wd * wd, 2 * zeta * w0 * wd);
    const curX = 30 + ((wd - 0.2) / 7.3) * (split - 50);
    const curY = base1 - Math.min(1.05, ampCur / Math.max(3, maxA)) * scaleH;
    ctx.fillStyle = c2;
    ctx.beginPath(); ctx.arc(curX, curY, 6, 0, Math.PI * 2); ctx.fill();

    // Right: Time domain steady-state + transient
    const rx0 = split + 25, rw = w - rx0 - 25, midY = h * 0.52;
    ctx.strokeStyle = axis;
    ctx.beginPath(); ctx.moveTo(rx0, midY); ctx.lineTo(rx0 + rw, midY); ctx.stroke();
    const phi = Math.atan2(2 * zeta * w0 * wd, w0 * w0 - wd * wd);
    ctx.strokeStyle = c3; ctx.lineWidth = 2.2;
    ctx.beginPath();
    for (let i = 0; i <= 160; i++) {
      const tau = (i / 160) * 12;
      const y = Math.min(1.4, ampCur / 3.2) * Math.cos(wd * (tau + tAnim) - phi);
      const px = rx0 + (i / 160) * rw;
      const py = midY - y * (h * 0.28);
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();

    ctx.fillStyle = fg; ctx.font = "600 12px Inter, sans-serif";
    ctx.fillText("Frequency Resonance A(ω)", 30, 24);
    ctx.fillText("Steady-State Response x(t)", rx0, 24);

    setReadout($("#oscReadout"), [
      ["Quality Factor Q", (1 / (2 * zeta)).toFixed(2)],
      ["Gain A(ω_d)", ampCur.toFixed(2) + "×"],
      ["Phase Lag φ", (phi * 180 / Math.PI).toFixed(1) + "°"],
      ["Damping Regime", zeta < 1 ? "Underdamped" : zeta === 1 ? "Critical" : "Overdamped"]
    ]);
  }

  /* -------------------------------------------------- 4. WAVE OPTICS */
  function wavelengthToRGB(wl) {
    let r = 0, g = 0, b = 0;
    if (wl < 440) { r = -(wl - 440) / 60; b = 1; }
    else if (wl < 490) { g = (wl - 440) / 50; b = 1; }
    else if (wl < 510) { g = 1; b = -(wl - 510) / 20; }
    else if (wl < 580) { r = (wl - 510) / 70; g = 1; }
    else if (wl < 645) { r = 1; g = -(wl - 645) / 65; }
    else { r = 1; }
    return "rgb(" + Math.round(r * 235) + "," + Math.round(g * 225) + "," + Math.round(b * 235) + ")";
  }

  function drawOptics() {
    const cv = $("#optCanvas"); if (!cv) return;
    const { ctx, w, h, c2, axis, fg } = prepCanvas(cv);
    const lam = parseFloat($("#optLam").value);
    const d = parseFloat($("#optD").value);
    const a = parseFloat($("#optA").value);
    const N = parseInt($("#optN").value, 10);
    $("#optLamV").textContent = lam + " nm";
    $("#optDV").textContent = d + " µm";
    $("#optAV").textContent = a + " µm";
    $("#optNV").textContent = String(N);

    const specCol = wavelengthToRGB(lam);
    const pad = 34, pw = w - pad * 2;
    const screenY = 34, screenH = 52;
    ctx.fillStyle = "#08090c";
    ctx.fillRect(pad, screenY, pw, screenH);

    const baseY = h - 42, graphH = h - 138;
    ctx.strokeStyle = axis;
    ctx.beginPath(); ctx.moveTo(pad, baseY); ctx.lineTo(w - pad, baseY); ctx.stroke();

    // Fraunhofer envelope
    ctx.strokeStyle = c2; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.4;
    ctx.beginPath();
    for (let i = 0; i <= pw; i++) {
      const sinTh = ((i / pw) - 0.5) * 0.14;
      const alpha = (Math.PI * a * 1000 * sinTh) / lam;
      const env = Math.abs(alpha) < 1e-4 ? 1 : Math.pow(Math.sin(alpha) / alpha, 2);
      const gy = baseY - env * graphH;
      if (i === 0) ctx.moveTo(pad + i, gy); else ctx.lineTo(pad + i, gy);
    }
    ctx.stroke(); ctx.setLineDash([]);

    // Exact N-slit intensity + glowing screen strip
    ctx.strokeStyle = specCol; ctx.lineWidth = 2.4;
    ctx.beginPath();
    for (let i = 0; i <= pw; i++) {
      const sinTh = ((i / pw) - 0.5) * 0.14;
      const alpha = (Math.PI * a * 1000 * sinTh) / lam;
      const beta = (Math.PI * d * 1000 * sinTh) / lam;
      const env = Math.abs(alpha) < 1e-4 ? 1 : Math.pow(Math.sin(alpha) / alpha, 2);
      let grat = 1;
      if (N > 1) {
        const s = Math.sin(beta);
        grat = Math.abs(s) < 1e-5 ? 1 : Math.pow(Math.sin(N * beta) / (N * s), 2);
      }
      const inten = env * grat;
      ctx.fillStyle = specCol;
      ctx.globalAlpha = Math.min(1, Math.pow(inten, 0.55));
      ctx.fillRect(pad + i, screenY + 2, 1.5, screenH - 4);
      ctx.globalAlpha = 1;

      const gy = baseY - inten * graphH;
      if (i === 0) ctx.moveTo(pad + i, gy); else ctx.lineTo(pad + i, gy);
    }
    ctx.stroke();

    const firstMaxDeg = (Math.asin(Math.min(1, lam / (d * 1000))) * 180 / Math.PI).toFixed(2);
    setReadout($("#optReadout"), [
      ["Wavelength λ", lam + " nm"],
      ["Ratio d / a", (d / a).toFixed(2)],
      ["1st Fringe θ₁", firstMaxDeg + "°"],
      ["Slit Count N", String(N)]
    ]);
  }

  /* -------------------------------------------------- 5. ELECTROSTATICS */
  let charges = [{ x: 0.35, y: 0.5, q: 1 }, { x: 0.65, y: 0.5, q: -1 }];
  let addSign = 1;
  let probe = { x: 0.5, y: 0.35 };

  function setFieldPreset(p) {
    if (p === "dipole") charges = [{ x: 0.36, y: 0.5, q: 1 }, { x: 0.64, y: 0.5, q: -1 }];
    else if (p === "like") charges = [{ x: 0.36, y: 0.5, q: 1 }, { x: 0.64, y: 0.5, q: 1 }];
    else charges = [{ x: 0.38, y: 0.34, q: 1 }, { x: 0.62, y: 0.34, q: -1 }, { x: 0.38, y: 0.66, q: -1 }, { x: 0.62, y: 0.66, q: 1 }];
  }

  function evalField(nx, ny) {
    let ex = 0, ey = 0, v = 0;
    charges.forEach(function (c) {
      const dx = nx - c.x, dy = ny - c.y;
      const r2 = dx * dx + dy * dy + 0.0004;
      const r = Math.sqrt(r2);
      ex += (c.q * dx) / (r2 * r);
      ey += (c.q * dy) / (r2 * r);
      v += c.q / r;
    });
    return { ex, ey, v };
  }

  function drawFields() {
    const cv = $("#fldCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, fg } = prepCanvas(cv);

    // Draw field streamlines from each positive (or negative) charge
    charges.forEach(function (c) {
      const rays = 12;
      const dir = c.q > 0 ? 1 : -1;
      for (let k = 0; k < rays; k++) {
        const a = (k / rays) * Math.PI * 2;
        let x = c.x + Math.cos(a) * 0.022;
        let y = c.y + Math.sin(a) * 0.022;
        ctx.strokeStyle = c1; ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(x * w, y * h);
        for (let s = 0; s < 140; s++) {
          const f = evalField(x, y);
          const mag = Math.hypot(f.ex, f.ey);
          if (mag < 1e-4) break;
          x += dir * (f.ex / mag) * 0.008;
          y += dir * (f.ey / mag) * 0.008;
          ctx.lineTo(x * w, y * h);
          if (x < 0 || x > 1 || y < 0 || y > 1) break;
          if (charges.some((o) => o !== c && Math.hypot(x - o.x, y - o.y) < 0.022)) break;
        }
        ctx.stroke();
      }
    });

    // Draw charges
    charges.forEach(function (c) {
      ctx.fillStyle = c.q > 0 ? c2 : c1;
      ctx.beginPath(); ctx.arc(c.x * w, c.y * h, 11, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.font = "700 14px Inter, sans-serif";
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      ctx.fillText(c.q > 0 ? "+" : "−", c.x * w, c.y * h + 1);
    });
    ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";

    // Probe readout
    const pr = evalField(probe.x, probe.y);
    ctx.fillStyle = c3;
    ctx.beginPath(); ctx.arc(probe.x * w, probe.y * h, 4.5, 0, Math.PI * 2); ctx.fill();

    setReadout($("#fldReadout"), [
      ["Total Charges", String(charges.length)],
      ["Net Charge Q", String(charges.reduce((s, c) => s + c.q, 0))],
      ["Probe |E|", Math.hypot(pr.ex, pr.ey).toFixed(1) + " N/C"],
      ["Probe V", pr.v.toFixed(2) + " V"]
    ]);
  }

  /* -------------------------------------------------- 6. MINKOWSKI RELATIVITY */
  let showHyper = true, showCone = true;
  function drawRelativity() {
    const cv = $("#relCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, axis, fg } = prepCanvas(cv);
    const beta = parseFloat($("#relBeta").value);
    const gamma = 1 / Math.sqrt(1 - beta * beta);
    $("#relBetaV").textContent = beta.toFixed(2);

    const cx = w * 0.5, cy = h * 0.54, sc = Math.min(w, h) * 0.36;
    ctx.strokeStyle = axis; ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.moveTo(cx - sc, cy); ctx.lineTo(cx + sc, cy);
    ctx.moveTo(cx, cy - sc); ctx.lineTo(cx, cy + sc);
    ctx.stroke();

    if (showCone) {
      ctx.strokeStyle = c2; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(cx - sc, cy + sc); ctx.lineTo(cx + sc, cy - sc);
      ctx.moveTo(cx - sc, cy - sc); ctx.lineTo(cx + sc, cy + sc);
      ctx.stroke(); ctx.setLineDash([]);
    }

    if (showHyper) {
      ctx.strokeStyle = c3; ctx.lineWidth = 1.5;
      [0.35, 0.65].forEach(function (tau) {
        ctx.beginPath();
        for (let i = -80; i <= 80; i += 4) {
          const x = (i / 80) * 0.78;
          const ct = Math.sqrt(tau * tau + x * x);
          const px = cx + x * sc, py = cy - ct * sc;
          if (i === -80) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.stroke();
      });
    }

    // Boosted axes ct' and x'
    ctx.strokeStyle = c1; ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(cx - beta * sc * 0.9, cy + sc * 0.9);
    ctx.lineTo(cx + beta * sc * 0.9, cy - sc * 0.9);
    ctx.moveTo(cx - sc * 0.9, cy + beta * sc * 0.9);
    ctx.lineTo(cx + sc * 0.9, cy - beta * sc * 0.9);
    ctx.stroke();

    ctx.fillStyle = fg; ctx.font = "600 12px Inter, sans-serif";
    ctx.fillText("ct", cx + 6, cy - sc + 14);
    ctx.fillText("x", cx + sc - 14, cy - 6);
    ctx.fillStyle = c1;
    ctx.fillText("ct′", cx + beta * sc * 0.9 + 6, cy - sc * 0.9 + 6);
    ctx.fillText("x′", cx + sc * 0.9 - 10, cy - beta * sc * 0.9 - 6);

    setReadout($("#relReadout"), [
      ["Lorentz γ", gamma.toFixed(3)],
      ["Time Dilation", gamma.toFixed(2) + "×"],
      ["Length Contraction", (1 / gamma).toFixed(3) + " L₀"],
      ["Kinetic Energy", (gamma - 1).toFixed(3) + " mc²"]
    ]);
  }

  /* -------------------------------------------------- 7. QUANTUM EXPLORER */
  let qmMode = "tunnel";
  function hermite(n, x) {
    if (n === 0) return 1;
    if (n === 1) return 2 * x;
    let h0 = 1, h1 = 2 * x;
    for (let k = 2; k <= n; k++) {
      const h2 = 2 * x * h1 - 2 * (k - 1) * h0;
      h0 = h1; h1 = h2;
    }
    return h1;
  }
  function fact(n) { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; }

  function drawQuantum() {
    const cv = $("#qmCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, axis, fg } = prepCanvas(cv);
    const p1 = parseFloat($("#qmParam").value);
    const p2 = parseFloat($("#qmSub").value);
    $("#qmParamV").textContent = qmMode === "qho" ? String(Math.round(p1)) : p1.toFixed(2);
    $("#qmSubV").textContent = qmMode === "qho" ? String(Math.round(p2)) : p2.toFixed(1);

    if (qmMode === "tunnel") {
      const ratio = p1, L = p2;
      const bx1 = w * (0.5 - 0.05 * L), bx2 = w * (0.5 + 0.05 * L);
      const base = h * 0.78, barH = h * 0.5;
      ctx.fillStyle = "rgba(179,50,36,0.14)";
      ctx.fillRect(bx1, base - barH, bx2 - bx1, barH);
      ctx.strokeStyle = c2; ctx.strokeRect(bx1, base - barH, bx2 - bx1, barH);

      const kappa = Math.sqrt(Math.max(0.01, Math.abs(1 - ratio))) * 2.2;
      let T = 1;
      if (ratio < 1) {
        const sh = Math.sinh(kappa * L);
        T = 1 / (1 + (sh * sh) / (4 * ratio * (1 - ratio)));
      } else if (ratio > 1) {
        const sn = Math.sin(kappa * L);
        T = 1 / (1 + (sn * sn) / (4 * ratio * (ratio - 1)));
      }
      const eY = base - ratio * barH * 0.85;
      ctx.strokeStyle = c1; ctx.lineWidth = 2.3;
      ctx.beginPath();
      for (let x = 24; x <= w - 24; x += 2) {
        let psi = 0;
        if (x < bx1) psi = Math.sin(x * 0.09 - tAnim * 3.5) + Math.sqrt(1 - T) * Math.sin(-x * 0.09 - tAnim * 3.5);
        else if (x <= bx2) {
          const u = (x - bx1) / (bx2 - bx1);
          psi = (ratio < 1 ? Math.exp(-u * kappa * L * 0.8) : 0.85) * Math.sin(bx1 * 0.09 - tAnim * 3.5 + u * 2);
        } else psi = Math.sqrt(T) * Math.sin(x * 0.09 - tAnim * 3.5);
        const py = eY - psi * 28;
        if (x === 24) ctx.moveTo(x, py); else ctx.lineTo(x, py);
      }
      ctx.stroke();
      setReadout($("#qmReadout"), [
        ["Energy Ratio E/V₀", ratio.toFixed(2)],
        ["Barrier Width L", L.toFixed(1)],
        ["Transmission T", (T * 100).toFixed(1) + "%"],
        ["Reflection R", ((1 - T) * 100).toFixed(1) + "%"]
      ]);
    } else if (qmMode === "qho") {
      const n1 = Math.round(p1), n2 = Math.round(p2);
      const midY = h * 0.66, cx = w * 0.5;
      // Parabolic potential V(x)
      ctx.strokeStyle = axis; ctx.lineWidth = 1.6;
      ctx.beginPath();
      for (let i = -100; i <= 100; i++) {
        const u = (i / 100) * 3.8;
        const px = cx + (u / 4.2) * (w * 0.44);
        const py = midY - u * u * 16;
        if (i === -100) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();

      const cN1 = 1 / Math.sqrt(Math.pow(2, n1) * fact(n1) * Math.sqrt(Math.PI));
      const cN2 = 1 / Math.sqrt(Math.pow(2, n2) * fact(n2) * Math.sqrt(Math.PI));
      ctx.strokeStyle = c1; ctx.lineWidth = 2.4;
      ctx.beginPath();
      for (let i = -120; i <= 120; i++) {
        const u = (i / 120) * 3.8;
        const g = Math.exp(-0.5 * u * u);
        const pA = cN1 * hermite(n1, u) * g;
        const pB = cN2 * hermite(n2, u) * g;
        const dens = 0.5 * (pA * pA + pB * pB + 2 * pA * pB * Math.cos((n2 - n1) * tAnim * 1.4));
        const px = cx + (u / 4.2) * (w * 0.44);
        const py = midY - dens * 260;
        if (i === -120) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      setReadout($("#qmReadout"), [
        ["Superposition", "|n=" + n1 + "⟩ + |n=" + n2 + "⟩"],
        ["Beat Frequency", "|" + (n2 - n1) + "| ω"],
        ["Zero-Point E₀", "½ ℏω"],
        ["Plotted", "|Ψ(x,t)|² Density"]
      ]);
    } else {
      // Hydrogen radial distributions 1s, 2p, 3d
      const orb = Math.min(3, Math.max(1, Math.round(p1)));
      const base = h * 0.78, padL = 46, pw = w - 80;
      ctx.strokeStyle = axis;
      ctx.beginPath(); ctx.moveTo(padL, base); ctx.lineTo(w - 30, base); ctx.stroke();
      ctx.strokeStyle = c3; ctx.lineWidth = 2.5;
      ctx.beginPath();
      for (let i = 0; i <= 200; i++) {
        const r = (i / 200) * 20;
        let R = 0;
        if (orb === 1) R = 2 * Math.exp(-r);
        else if (orb === 2) R = (r / (2 * Math.sqrt(6))) * Math.exp(-r / 2);
        else R = (4 / (81 * Math.sqrt(30))) * r * r * Math.exp(-r / 3);
        const prob = r * r * R * R;
        const px = padL + (i / 200) * pw;
        const py = base - prob * (h * 0.95);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      setReadout($("#qmReadout"), [
        ["Orbital", orb === 1 ? "1s (n=1, l=0)" : orb === 2 ? "2p (n=2, l=1)" : "3d (n=3, l=2)"],
        ["Energy E_n", (-13.6 / (orb * orb)).toFixed(2) + " eV"],
        ["Peak Radius", (orb * orb) + " a₀"],
        ["Bohr Radius a₀", "0.529 Å"]
      ]);
    }
  }

  /* -------------------------------------------------- 8. THERMODYNAMICS */
  let thMode = "mb";
  function drawThermo() {
    const cv = $("#thCanvas"); if (!cv) return;
    const { ctx, w, h, c1, c2, c3, axis, fg } = prepCanvas(cv);
    const T = parseFloat($("#thTemp").value);
    $("#thTempV").textContent = T + " K";
    const padL = 46, base = h * 0.78, pw = w - 80, ph = h * 0.56;
    ctx.strokeStyle = axis;
    ctx.beginPath(); ctx.moveTo(padL, base); ctx.lineTo(w - 30, base); ctx.stroke();

    if (thMode === "mb") {
      // Maxwell-Boltzmann for N2
      const a = 0.0017 / (T / 300);
      let maxF = 0;
      for (let v = 0; v <= 1600; v += 15) {
        const f = Math.pow(a, 1.5) * v * v * Math.exp(-a * v * v * 0.0028);
        if (f > maxF) maxF = f;
      }
      ctx.strokeStyle = c1; ctx.lineWidth = 2.5;
      ctx.beginPath();
      for (let i = 0; i <= 160; i++) {
        const v = (i / 160) * 1600;
        const f = Math.pow(a, 1.5) * v * v * Math.exp(-a * v * v * 0.0028);
        const px = padL + (i / 160) * pw;
        const py = base - (f / (maxF || 1)) * ph;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      const vrms = Math.sqrt((3 * 8.314 * T) / 0.028);
      setReadout($("#thReadout"), [
        ["Temperature", T + " K"],
        ["v_rms (N₂)", Math.round(vrms) + " m/s"],
        ["v_p (Most Prob.)", Math.round(vrms * 0.816) + " m/s"],
        ["Mean Kinetic E", ((1.5 * 8.617e-5 * T) * 1000).toFixed(1) + " meV"]
      ]);
    } else if (thMode === "carnot") {
      const Tc = 260, Th = Math.max(320, T);
      const eta = 1 - Tc / Th;
      // Draw schematic Carnot P-V loop
      ctx.strokeStyle = c2; ctx.lineWidth = 2.6;
      ctx.beginPath();
      const pts = [[0.22, 0.25], [0.46, 0.42], [0.76, 0.72], [0.44, 0.56]];
      pts.forEach((pt, i) => {
        const px = padL + pt[0] * pw, py = base - (1 - pt[1]) * ph;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      });
      ctx.closePath();
      ctx.fillStyle = "rgba(179,50,36,0.12)";
      ctx.fill(); ctx.stroke();
      setReadout($("#thReadout"), [
        ["Hot Reservoir T_H", Th + " K"],
        ["Cold Reservoir T_C", Tc + " K"],
        ["Carnot η_max", (eta * 100).toFixed(1) + "%"],
        ["Cycle Strokes", "2 Isotherms + 2 Adiabats"]
      ]);
    } else {
      // FD vs BE vs MB occupation
      const beta = 300 / T;
      ctx.lineWidth = 2.4;
      [
        ["FD", c1, (x) => 1 / (Math.exp(beta * x) + 1)],
        ["MB", c3, (x) => Math.exp(-beta * x)],
        ["BE", c2, (x) => x > 0.12 ? Math.min(2.2, 1 / (Math.exp(beta * x) - 1)) : 2.2]
      ].forEach(function (spec) {
        ctx.strokeStyle = spec[1];
        ctx.beginPath();
        for (let i = 0; i <= 140; i++) {
          const x = -2.2 + (i / 140) * 5.2;
          const n = spec[2](x);
          const px = padL + (i / 140) * pw;
          const py = base - (Math.min(2.2, n) / 2.2) * ph;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.stroke();
      });
      setReadout($("#thReadout"), [
        ["Temperature", T + " K"],
        ["Blue Curve", "Fermi–Dirac (Pauli ≤ 1)"],
        ["Red Curve", "Bose–Einstein (Bunching)"],
        ["Teal Curve", "Maxwell–Boltzmann"]
      ]);
    }
  }

  function renderActive() {
    if (activeTab === "projectile") drawProjectile();
    else if (activeTab === "orbits") drawOrbits();
    else if (activeTab === "oscillator") drawOscillator();
    else if (activeTab === "optics") drawOptics();
    else if (activeTab === "fields") drawFields();
    else if (activeTab === "relativity") drawRelativity();
    else if (activeTab === "quantum") drawQuantum();
    else if (activeTab === "thermo") drawThermo();
  }

  function switchTab(name) {
    if (!$(`[data-pane="${name}"]`)) name = "projectile";
    activeTab = name;
    $$("#physLabTabs .tab").forEach(function (b) {
      const on = b.getAttribute("data-tab") === name;
      b.classList.toggle("on", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
    $$(".tabpane").forEach(function (p) {
      p.classList.toggle("on", p.getAttribute("data-pane") === name);
    });
    renderActive();
  }

  function init() {
    $$("#physLabTabs .tab").forEach((b) => {
      b.addEventListener("click", () => {
        const t = b.getAttribute("data-tab");
        history.replaceState(null, "", "#" + t);
        switchTab(t);
      });
    });

    $$("[data-pr-g]").forEach((b) => {
      b.addEventListener("click", () => {
        prG = parseFloat(b.getAttribute("data-pr-g"));
        $$("[data-pr-g]").forEach((x) => x.classList.toggle("on", x === b));
      });
    });

    const grBtn = $("#orbGrToggle");
    if (grBtn) grBtn.addEventListener("click", () => {
      const sl = $("#orbGr");
      sl.value = parseFloat(sl.value) > 0 ? "0" : "0.025";
      resetOrbit();
    });
    const orbResetBtn = $("#orbReset");
    if (orbResetBtn) orbResetBtn.addEventListener("click", resetOrbit);
    $("#orbVel").addEventListener("input", resetOrbit);

    $$("[data-fld-preset]").forEach((b) => {
      b.addEventListener("click", () => {
        setFieldPreset(b.getAttribute("data-fld-preset"));
        $$("[data-fld-preset]").forEach((x) => x.classList.toggle("on", x === b));
      });
    });
    $$("[data-fld-sign]").forEach((b) => {
      b.addEventListener("click", () => {
        addSign = parseInt(b.getAttribute("data-fld-sign"), 10);
        $$("[data-fld-sign]").forEach((x) => x.classList.toggle("on", x === b));
      });
    });

    const fldCv = $("#fldCanvas");
    if (fldCv) {
      fldCv.addEventListener("mousemove", (e) => {
        const r = fldCv.getBoundingClientRect();
        probe = { x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height };
      });
      fldCv.addEventListener("click", (e) => {
        const r = fldCv.getBoundingClientRect();
        charges.push({ x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.height, q: addSign });
        if (charges.length > 10) charges.shift();
      });
    }

    $("#relHyperBtn").addEventListener("click", function () {
      showHyper = !showHyper;
      this.classList.toggle("on", showHyper);
    });
    $("#relConeBtn").addEventListener("click", function () {
      showCone = !showCone;
      this.classList.toggle("on", showCone);
    });

    $$("[data-qm-mode]").forEach((b) => {
      b.addEventListener("click", () => {
        qmMode = b.getAttribute("data-qm-mode");
        $$("[data-qm-mode]").forEach((x) => x.classList.toggle("on", x === b));
        const p = $("#qmParam"), s = $("#qmSub");
        if (qmMode === "tunnel") {
          $("#qmParamLabel").innerHTML = 'Energy E / V₀ <span class="val" id="qmParamV">0.75</span>';
          p.min = 0.15; p.max = 2.0; p.step = 0.05; p.value = 0.75;
          $("#qmSubLabel").innerHTML = 'Barrier Width L <span class="val" id="qmSubV">1.8</span>';
          s.min = 0.5; s.max = 4.0; s.step = 0.1; s.value = 1.8;
        } else if (qmMode === "qho") {
          $("#qmParamLabel").innerHTML = 'State n₁ <span class="val" id="qmParamV">0</span>';
          p.min = 0; p.max = 5; p.step = 1; p.value = 0;
          $("#qmSubLabel").innerHTML = 'State n₂ <span class="val" id="qmSubV">2</span>';
          s.min = 0; s.max = 5; s.step = 1; s.value = 2;
        } else {
          $("#qmParamLabel").innerHTML = 'Orbital n (1s / 2p / 3d) <span class="val" id="qmParamV">2</span>';
          p.min = 1; p.max = 3; p.step = 1; p.value = 2;
          $("#qmSubLabel").innerHTML = 'Scale <span class="val" id="qmSubV">1.0</span>';
          s.min = 1; s.max = 1; s.step = 1; s.value = 1;
        }
      });
    });

    $$("[data-th-mode]").forEach((b) => {
      b.addEventListener("click", () => {
        thMode = b.getAttribute("data-th-mode");
        $$("[data-th-mode]").forEach((x) => x.classList.toggle("on", x === b));
      });
    });

    const h = (location.hash || "").replace(/^#/, "");
    switchTab(h || "projectile");
    window.addEventListener("hashchange", () => {
      const hh = (location.hash || "").replace(/^#/, "");
      if (hh) switchTab(hh);
    });

    function loop() {
      tAnim += 0.016;
      renderActive();
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
