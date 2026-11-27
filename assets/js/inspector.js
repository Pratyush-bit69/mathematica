/* ==========================================================================
   MATHEMATICA — Original Interactive Controller & Math X-Ray HUD
   - Bespoke "X-Ray" Observatory HUD (FPS, Vertices, Box Model, 12-Col Grid,
     3D Wireframe, & Equation Spotlight highlighting every KaTeX formula!)
   - Scroll-Scrubbed Ink Manifesto Illumination
   - Counter-Scrolling Dual-Row Mathematical Identity Ribbon
   - Observatory Volume Card Focus Coupling & Magnetic Micro-Physics
   ========================================================================== */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------ 1. Cursor Spotlight & Magnetic UI */
  function initMicroPhysics() {
    if (reduced) return;

    const SPOT_SEL = ".vol, .feat, .companion-card, .plate-card, .foundry-card, .plate-frame";
    document.addEventListener("pointermove", function (e) {
      const card = e.target.closest ? e.target.closest(SPOT_SEL) : null;
      if (!card) return;
      const r = card.getBoundingClientRect();
      const x = ((e.clientX - r.left) / Math.max(1, r.width)) * 100;
      const y = ((e.clientY - r.top) / Math.max(1, r.height)) * 100;
      card.style.setProperty("--mx", x.toFixed(1) + "%");
      card.style.setProperty("--my", y.toFixed(1) + "%");
    }, { passive: true });

    // Subtle magnetic pull on hero & observatory CTAs
    $$(".btn-primary, .btn-accent, .xray-nav-pill").forEach(function (btn) {
      btn.addEventListener("pointermove", function (e) {
        if (window.innerWidth < 900) return;
        const r = btn.getBoundingClientRect();
        const dx = (e.clientX - (r.left + r.width / 2)) * 0.12;
        const dy = (e.clientY - (r.top + r.height / 2)) * 0.16;
        btn.style.transform = "translate3d(" + dx.toFixed(1) + "px, " + dy.toFixed(1) + "px, 0)";
      });
      btn.addEventListener("pointerleave", function () {
        btn.style.transform = "";
      });
    });

    // Subtle 3D perspective tilt on Hero Specimen Plate
    const plate = $(".plate-frame");
    if (plate) {
      plate.addEventListener("pointermove", function (e) {
        if (window.innerWidth < 960) return;
        const r = plate.getBoundingClientRect();
        const nx = (e.clientX - r.left) / r.width - 0.5;
        const ny = (e.clientY - r.top) / r.height - 0.5;
        plate.style.transform =
          "perspective(1150px) rotateY(" + (nx * 4.0).toFixed(2) + "deg) rotateX(" + (-ny * 3.5).toFixed(2) + "deg)";
      });
      plate.addEventListener("pointerleave", function () {
        plate.style.transform = "";
      });
    }
  }

  /* ---------------------------- 3. Observatory Volume Card Focus Coupling */
  function initFoundryCards() {
    const cards = $$(".foundry-card[data-foundry-vol]");
    if (!cards.length) return;
    cards.forEach(function (card) {
      const idx = parseInt(card.getAttribute("data-foundry-vol"), 10);
      card.addEventListener("focus", function () {
        document.dispatchEvent(new CustomEvent("studio-card-focus", { detail: { index: idx } }));
      });
    });
  }

  /* ----------------------------- 4. Scroll-Scrubbed Ink Manifesto Reveal */
  function initManifestoScrub() {
    const el = $("#manifestoText");
    if (!el) return;

    const raw = el.textContent.trim().replace(/\s+/g, " ");
    const words = raw.split(" ");
    el.innerHTML = words.map(function (w) {
      return '<span class="m-word">' + w.replace(/&/g, "&amp;").replace(/</g, "&lt;") + "</span> ";
    }).join("");

    const spans = $$(".m-word", el);

    function scrub() {
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight || 800;
      const start = vh * 0.88;
      const end = vh * 0.20;
      const prog = Math.max(0, Math.min(1, (start - r.top) / Math.max(1, start - end + r.height * 0.35)));
      const litCount = reduced ? spans.length : Math.round(prog * spans.length);
      for (let i = 0; i < spans.length; i++) {
        spans[i].classList.toggle("lit", i < Math.max(8, litCount));
      }
    }

    window.addEventListener("scroll", scrub, { passive: true });
    window.addEventListener("resize", scrub);
    scrub();
  }

  /* ------------------- 5. Dual-Row Counter-Scrolling Mathematical Ribbon */
  function initMathRibbon() {
    const row1 = $("#ribbonRow1");
    const row2 = $("#ribbonRow2");
    if (!row1 || reduced) return;

    let x1 = 0, x2 = 0;
    let lastScroll = window.scrollY;
    let boost = 0;
    let paused = false;

    const band = row1.closest(".math-ribbon-band");
    if (band) {
      band.addEventListener("pointerenter", function () { paused = true; });
      band.addEventListener("pointerleave", function () { paused = false; });
    }

    window.addEventListener("scroll", function () {
      const dy = window.scrollY - lastScroll;
      lastScroll = window.scrollY;
      boost = Math.max(-16, Math.min(16, boost + dy * 0.12));
    }, { passive: true });

    let last = performance.now();
    function tick(now) {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      boost *= 0.92;
      const speedMul = paused ? 0.22 : 1.0;

      const half1 = row1.scrollWidth / 2;
      if (half1 > 100) {
        x1 -= (24 * dt * speedMul) + boost * 0.55;
        if (x1 <= -half1) x1 += half1;
        if (x1 > 0) x1 -= half1;
        row1.style.transform = "translate3d(" + x1.toFixed(1) + "px, 0, 0)";
      }
      if (row2) {
        const half2 = row2.scrollWidth / 2;
        if (half2 > 100) {
          x2 += (19 * dt * speedMul) + boost * 0.45;
          if (x2 >= 0) x2 -= half2;
          if (x2 < -half2) x2 += half2;
          row2.style.transform = "translate3d(" + x2.toFixed(1) + "px, 0, 0)";
        }
      }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* ------------------------------------- 6. Bespoke "Math X-Ray" HUD */
  function initMathXRay() {
    const tools = $(".nav-tools");
    if (!tools) return;

    if (!$("[data-inspect-toggle]", tools)) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "xray-nav-pill";
      btn.setAttribute("data-inspect-toggle", "1");
      btn.setAttribute("aria-pressed", "false");
      btn.title = "Open Math X-Ray HUD — inspect equations, layout & 3D shaders (shortcut: I)";
      btn.innerHTML =
        '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">' +
          '<circle cx="9" cy="9" r="5.5"/><path d="M9 1.5v2.5M9 14v2.5M1.5 9H4M14 9h2.5"/>' +
        "</svg>" +
        "<span>X-Ray</span>";
      const themeBtn = $("[data-theme-toggle]", tools);
      if (themeBtn) tools.insertBefore(btn, themeBtn);
      else tools.appendChild(btn);
    }

    let active = false;
    let gridOn = false;
    let eqSpotOn = false;
    let hudEl = null;
    let boxEl = null;
    let gridEl = null;
    let rafId = 0;
    let frames = 0;
    let fpsTime = performance.now();

    function buildHUD() {
      if (hudEl) return;

      boxEl = document.createElement("div");
      boxEl.className = "xray-box";
      boxEl.innerHTML = '<div class="xray-tag"></div>';
      document.body.appendChild(boxEl);

      gridEl = document.createElement("div");
      gridEl.className = "xray-grid";
      gridEl.innerHTML = '<div class="xray-grid-inner">' +
        Array.from({ length: 12 }, function () { return "<div></div>"; }).join("") +
        "</div>";
      document.body.appendChild(gridEl);

      const eqCount = $$(".katex").length;
      const verts = window.Atelier3D && window.Atelier3D.vertexCount ? window.Atelier3D.vertexCount() : 0;

      hudEl = document.createElement("aside");
      hudEl.className = "xray-hud";
      hudEl.setAttribute("aria-label", "Math X-Ray Observatory HUD");
      hudEl.innerHTML =
        '<div class="xray-hud-head">' +
          '<span class="xray-badge">MATHEMATICA · X-RAY</span>' +
          '<button type="button" class="xray-close" data-xray-close aria-label="Close X-Ray HUD">×</button>' +
        "</div>" +
        '<div class="xray-metrics">' +
          '<div><span>FPS</span><b id="xrayFps">60</b></div>' +
          '<div><span>KaTeX</span><b id="xrayEqCount">' + eqCount + "</b></div>" +
          '<div><span>3D Verts</span><b id="xrayVerts">' + (verts ? verts.toLocaleString() : "2D") + "</b></div>" +
        "</div>" +
        '<div class="xray-target" id="xrayTarget">Hover any element for geometry &amp; typography metrics</div>' +
        '<div class="xray-actions">' +
          '<button type="button" class="xray-btn" id="xrayEqBtn">Eq. Spotlight</button>' +
          '<button type="button" class="xray-btn" id="xrayGridBtn">12-Col Grid</button>' +
          '<button type="button" class="xray-btn" id="xrayWireBtn">3D Wire</button>' +
        "</div>";
      document.body.appendChild(hudEl);

      hudEl.addEventListener("click", function (e) {
        if (e.target.closest("[data-xray-close]")) { toggle(false); return; }
        if (e.target.closest("#xrayEqBtn")) {
          eqSpotOn = !eqSpotOn;
          document.body.classList.toggle("xray-eq-spotlight", eqSpotOn);
          $("#xrayEqBtn", hudEl).classList.toggle("on", eqSpotOn);
        }
        if (e.target.closest("#xrayGridBtn")) {
          gridOn = !gridOn;
          gridEl.classList.toggle("on", gridOn);
          $("#xrayGridBtn", hudEl).classList.toggle("on", gridOn);
        }
        if (e.target.closest("#xrayWireBtn")) {
          if (window.Atelier3D) {
            const next = !window.Atelier3D.isWireframe();
            window.Atelier3D.setWireframe(next);
            $("#xrayWireBtn", hudEl).classList.toggle("on", next);
          }
        }
      });
    }

    function onHover(e) {
      if (!active || !boxEl) return;
      const el = e.target;
      if (!el || el.closest(".xray-hud, .xray-box, .xray-grid")) {
        boxEl.style.opacity = "0";
        return;
      }
      const r = el.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) return;
      boxEl.style.opacity = "1";
      boxEl.style.left = r.left + "px";
      boxEl.style.top = r.top + "px";
      boxEl.style.width = r.width + "px";
      boxEl.style.height = r.height + "px";

      const cs = getComputedStyle(el);
      const tag = el.tagName.toLowerCase();
      const cls = (typeof el.className === "string" && el.className.trim())
        ? "." + el.className.trim().split(/\s+/).slice(0, 2).join(".")
        : "";
      const dim = Math.round(r.width) + "×" + Math.round(r.height) + "px";
      const font = cs.fontFamily.split(",")[0].replace(/['"]/g, "") + " " + cs.fontSize;

      $(".xray-tag", boxEl).textContent = tag + cls + " · " + dim;
      const tgt = $("#xrayTarget", hudEl);
      if (tgt) tgt.innerHTML = "<code>" + tag + cls + "</code> · <b>" + dim + "</b> · " + font;
    }

    function fpsLoop(now) {
      if (!active) return;
      frames++;
      if (now - fpsTime >= 500) {
        const fps = Math.round((frames * 1000) / (now - fpsTime));
        frames = 0;
        fpsTime = now;
        const f = $("#xrayFps", hudEl);
        if (f) f.textContent = String(fps);
        const eq = $("#xrayEqCount", hudEl);
        if (eq) eq.textContent = String($$(".katex").length);
      }
      rafId = requestAnimationFrame(fpsLoop);
    }

    function toggle(force) {
      active = typeof force === "boolean" ? force : !active;
      buildHUD();
      document.body.classList.toggle("xray-active", active);
      hudEl.classList.toggle("open", active);
      $$("[data-inspect-toggle]").forEach(function (b) {
        b.classList.toggle("on", active);
        b.setAttribute("aria-pressed", active ? "true" : "false");
      });
      if (active) {
        frames = 0;
        fpsTime = performance.now();
        document.addEventListener("pointermove", onHover, { passive: true });
        rafId = requestAnimationFrame(fpsLoop);
      } else {
        document.removeEventListener("pointermove", onHover);
        cancelAnimationFrame(rafId);
        if (boxEl) boxEl.style.opacity = "0";
        if (gridEl) gridEl.classList.remove("on");
        gridOn = false;
        eqSpotOn = false;
        document.body.classList.remove("xray-eq-spotlight");
        ["#xrayGridBtn", "#xrayEqBtn", "#xrayWireBtn"].forEach(function (s) {
          const b = $(s, hudEl);
          if (b) b.classList.remove("on");
        });
        if (window.Atelier3D && window.Atelier3D.isWireframe()) {
          window.Atelier3D.setWireframe(false);
        }
      }
    }

    document.addEventListener("click", function (e) {
      if (e.target.closest("[data-inspect-toggle]")) toggle();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && active) { toggle(false); return; }
      if ((e.key === "i" || e.key === "I") && !e.metaKey && !e.ctrlKey && !e.altKey &&
          !/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement || {}).tagName || "") &&
          !(document.activeElement && document.activeElement.isContentEditable)) {
        if ($("#searchModal.open")) return;
        toggle();
      }
    });
  }

  /* --------------------------------- 6. Hero Stat Count-Up Micro-Polish */
  function initStatCounters() {
    if (reduced) return;
    const nums = $$("#statStrip .stat b");
    if (!nums.length) return;
    nums.forEach(function (el, idx) {
      const raw = el.textContent.replace(/,/g, "").trim();
      const target = parseInt(raw, 10);
      if (!isFinite(target) || target <= 0) return;
      const dur = 680 + idx * 90;
      const start = performance.now();
      function step(now) {
        const p = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - p, 3);
        const val = Math.max(1, Math.round(target * eased));
        el.textContent = val.toLocaleString();
        if (p < 1) requestAnimationFrame(step);
        else el.textContent = target.toLocaleString();
      }
      requestAnimationFrame(step);
    });
  }

  function boot() {
    initMicroPhysics();
    initFoundryCards();
    initManifestoScrub();
    initMathRibbon();
    initMathXRay();
    setTimeout(initStatCounters, 60);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
