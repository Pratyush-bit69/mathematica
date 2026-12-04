/* =======================================================================
   PHYSICA — Live Interactive Hero Physics Specimen Plate
   4 live instruments: Kepler Orbits, Double-Slit Optics, Quantum Tunneling,
   and Minkowski Spacetime.
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));

  function css(v) {
    return getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  }

  const PLATES = {
    kepler: {
      cap: "Fig. 3.1 · Keplerian Conics & Effective Potential",
      link: "physics-reader.html#ch3",
      linkText: "Ch. 3 · Gravitation →",
      label: "Eccentricity e",
      min: 0, max: 1.25, step: 0.05, val: 0.55,
      eq: (v) => "r(\\phi) = \\frac{p}{1 + " + v.toFixed(2) + "\\cos\\phi}"
    },
    optics: {
      cap: "Fig. 16.1 · Double-Slit Diffraction Envelope",
      link: "physics-reader.html#ch16",
      linkText: "Ch. 16 · Wave Optics →",
      label: "Ratio d / a",
      min: 1.5, max: 8, step: 0.5, val: 4.0,
      eq: (v) => "I(\\theta) = I_0\\cos^2(\\beta)\\,\\mathrm{sinc}^2\\!\\left(\\frac{\\beta}{" + v.toFixed(1) + "}\\right)"
    },
    quantum: {
      cap: "Fig. 18.1 · Quantum Barrier Tunneling T(E/V₀)",
      link: "physics-reader.html#ch18",
      linkText: "Ch. 18 · Quantum 1D →",
      label: "Energy E / V₀",
      min: 0.2, max: 2.0, step: 0.05, val: 0.75,
      eq: (v) => "E/V_0 = " + v.toFixed(2) + "\\;\\cdot\\;\\psi'' + \\frac{2m}{\\hbar^2}(E - V)\\psi = 0"
    },
    spacetime: {
      cap: "Fig. 17.1 · Minkowski Light Cone & Lorentz Boost",
      link: "physics-reader.html#ch17",
      linkText: "Ch. 17 · Relativity →",
      label: "Velocity β = v/c",
      min: -0.8, max: 0.8, step: 0.05, val: 0.55,
      eq: (v) => "\\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}} = " + (1 / Math.sqrt(1 - v * v)).toFixed(2)
    }
  };

  function init() {
    const canvas = $("#physHeroPlate");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const slider = $("#physPlateParam");
    const valEl = $("#physPlateParamVal");
    const lblEl = $("#physPlateParamLabel");
    const eqEl = $("#physPlateEq");
    const capEl = $("#physPlateCaption");
    const linkEl = $("#physPlateLink");

    let mode = "kepler";
    let param = 0.55;
    let time = 0;

    function updateMeta() {
      const cfg = PLATES[mode];
      if (capEl) capEl.textContent = cfg.cap;
      if (linkEl) {
        linkEl.href = cfg.link;
        linkEl.textContent = cfg.linkText;
      }
      if (eqEl && window.katex) {
        try {
          katex.render(cfg.eq(param), eqEl, { throwOnError: false, displayMode: false });
        } catch (e) { eqEl.textContent = ""; }
      }
    }

    function setMode(m) {
      if (!PLATES[m]) return;
      mode = m;
      const cfg = PLATES[m];
      param = cfg.val;
      if (slider && lblEl && valEl) {
        lblEl.textContent = cfg.label;
        slider.min = cfg.min;
        slider.max = cfg.max;
        slider.step = cfg.step;
        slider.value = cfg.val;
        valEl.textContent = String(cfg.val);
      }
      $$("#physPlateTabs .plate-tab").forEach(function (b) {
        const on = b.getAttribute("data-phys-plate") === m;
        b.classList.toggle("on", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
      updateMeta();
    }

    $$("#physPlateTabs .plate-tab").forEach(function (b) {
      b.addEventListener("click", function () {
        setMode(b.getAttribute("data-phys-plate"));
      });
    });
    if (slider) {
      slider.addEventListener("input", function () {
        param = parseFloat(slider.value);
        if (valEl) valEl.textContent = String(param);
        updateMeta();
      });
    }

    function draw() {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = Math.max(260, Math.round(rect.width));
      const h = Math.max(200, Math.round(rect.height));
      if (canvas.width !== w * dpr || canvas.height !== h * dpr) {
        canvas.width = w * dpr;
        canvas.height = h * dpr;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const bg = css("--plot-bg") || "#fcfaf4";
      const grid = css("--plot-grid") || "rgba(22,24,31,0.08)";
      const axis = css("--plot-axis") || "rgba(22,24,31,0.4)";
      const c1 = css("--phys") || "#1b4d7e";
      const c2 = css("--accent") || "#b33224";
      const c3 = css("--accent-3") || "#1d6b59";

      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, w, h);

      // Subtle grid
      ctx.strokeStyle = grid;
      ctx.lineWidth = 1;
      for (let gx = 28; gx < w; gx += 28) {
        ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, h); ctx.stroke();
      }
      for (let gy = 28; gy < h; gy += 28) {
        ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(w, gy); ctx.stroke();
      }

      const cx = w * 0.5, cy = h * 0.52;

      if (mode === "kepler") {
        const e = param;
        const fx = cx - (e < 0.9 ? e * 44 : 36);
        const p = 52;
        ctx.strokeStyle = c1;
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        let started = false;
        for (let i = 0; i <= 320; i++) {
          const th = (i / 320) * Math.PI * 2;
          const den = 1 + e * Math.cos(th);
          if (den <= 0.14) { started = false; continue; }
          const r = Math.min(260, p / den);
          const x = fx + r * Math.cos(th), y = cy - r * Math.sin(th);
          if (!started) { ctx.moveTo(x, y); started = true; }
          else ctx.lineTo(x, y);
        }
        ctx.stroke();

        // Central star at focus
        ctx.fillStyle = c2;
        ctx.beginPath(); ctx.arc(fx, cy, 6.5, 0, Math.PI * 2); ctx.fill();

        // Orbiting body
        const ang = e < 1 ? (time * 1.1) % (Math.PI * 2) : ((time * 0.9) % 3.4) - 1.7;
        const den = Math.max(0.18, 1 + e * Math.cos(ang));
        const r = Math.min(240, p / den);
        const px = fx + r * Math.cos(ang), py = cy - r * Math.sin(ang);
        ctx.strokeStyle = axis;
        ctx.setLineDash([3, 3]);
        ctx.beginPath(); ctx.moveTo(fx, cy); ctx.lineTo(px, py); ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = c3;
        ctx.beginPath(); ctx.arc(px, py, 5, 0, Math.PI * 2); ctx.fill();
      } else if (mode === "optics") {
        const ratio = param;
        const baseY = h * 0.78;
        ctx.strokeStyle = axis;
        ctx.beginPath(); ctx.moveTo(20, baseY); ctx.lineTo(w - 20, baseY); ctx.stroke();
        // Envelope
        ctx.strokeStyle = c2;
        ctx.setLineDash([4, 4]);
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        for (let i = 0; i <= w - 40; i++) {
          const u = ((i / (w - 40)) - 0.5) * 14;
          const alpha = u / ratio;
          const env = alpha === 0 ? 1 : Math.pow(Math.sin(alpha) / alpha, 2);
          const y = baseY - env * (h * 0.52);
          if (i === 0) ctx.moveTo(20 + i, y); else ctx.lineTo(20 + i, y);
        }
        ctx.stroke();
        ctx.setLineDash([]);
        // Interference fringes
        ctx.strokeStyle = c1;
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        for (let i = 0; i <= w - 40; i++) {
          const u = ((i / (w - 40)) - 0.5) * 14;
          const alpha = u / ratio;
          const env = alpha === 0 ? 1 : Math.pow(Math.sin(alpha) / alpha, 2);
          const intensity = env * Math.pow(Math.cos(u), 2);
          const y = baseY - intensity * (h * 0.52);
          if (i === 0) ctx.moveTo(20 + i, y); else ctx.lineTo(20 + i, y);
        }
        ctx.stroke();
      } else if (mode === "quantum") {
        const ratio = param;
        const bx1 = w * 0.42, bx2 = w * 0.58;
        const barH = h * 0.44;
        ctx.fillStyle = "rgba(179,50,36,0.14)";
        ctx.fillRect(bx1, h * 0.76 - barH, bx2 - bx1, barH);
        ctx.strokeStyle = c2;
        ctx.lineWidth = 1.5;
        ctx.strokeRect(bx1, h * 0.76 - barH, bx2 - bx1, barH);

        // Wavefunction Re(psi)
        const eY = h * 0.76 - ratio * barH * 0.85;
        const amp = 22;
        ctx.strokeStyle = c1;
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        for (let x = 18; x <= w - 18; x += 2) {
          let val = 0;
          if (x < bx1) {
            val = Math.sin(x * 0.11 - time * 3.0) + (ratio < 1 ? 0.55 : 0.2) * Math.sin(-x * 0.11 - time * 3.0);
          } else if (x <= bx2) {
            const u = (x - bx1) / (bx2 - bx1);
            if (ratio < 1) {
              val = Math.exp(-u * 2.4 * Math.sqrt(1 - ratio)) * Math.sin(bx1 * 0.11 - time * 3.0);
            } else {
              val = 0.8 * Math.sin(x * 0.08 - time * 3.0);
            }
          } else {
            const tr = ratio < 1 ? Math.exp(-2.4 * Math.sqrt(1 - ratio)) : 0.82;
            val = tr * Math.sin(x * 0.11 - time * 3.0);
          }
          const py = eY - val * amp;
          if (x === 18) ctx.moveTo(x, py); else ctx.lineTo(x, py);
        }
        ctx.stroke();
      } else if (mode === "spacetime") {
        const beta = param;
        ctx.strokeStyle = axis;
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(20, cy); ctx.lineTo(w - 20, cy);
        ctx.moveTo(cx, 18); ctx.lineTo(cx, h - 18);
        ctx.stroke();

        // Light cone
        ctx.strokeStyle = c2;
        ctx.setLineDash([5, 4]);
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(cx - 110, cy + 110); ctx.lineTo(cx + 110, cy - 110);
        ctx.moveTo(cx - 110, cy - 110); ctx.lineTo(cx + 110, cy + 110);
        ctx.stroke();
        ctx.setLineDash([]);

        // Boosted ct' and x' axes
        ctx.strokeStyle = c1;
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(cx - beta * 100, cy + 100); ctx.lineTo(cx + beta * 100, cy - 100);
        ctx.moveTo(cx - 100, cy + beta * 100); ctx.lineTo(cx + 100, cy - beta * 100);
        ctx.stroke();

        // Invariant hyperbola
        ctx.strokeStyle = c3;
        ctx.lineWidth = 1.7;
        ctx.beginPath();
        for (let i = -80; i <= 80; i += 4) {
          const px = cx + i;
          const py = cy - Math.sqrt(32 * 32 + i * i);
          if (i === -80) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.stroke();
      }

      time += 0.016;
      requestAnimationFrame(draw);
    }

    setMode("kepler");
    requestAnimationFrame(draw);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
