/* =======================================================================
   PHYSICA — 63-Chapter + 2-Appendix Compendium Reader
   Renders Intuition First, Fundamental Laws, Pitfall Alerts, Applications,
   Worked Examples, Graded Problems with Appendix A Solutions, 32 Figures & Tables.
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const PT = window.PHYSICS_TREATISE;
  const M = window.Mathematica || window.ESBF || {};
  if (!PT) return;

  const DONE_KEY = "physica:read";
  const SCALE_KEY = "physica:scale";
  let done = {};
  try { done = JSON.parse(localStorage.getItem(DONE_KEY) || "{}"); } catch (e) { done = {}; }

  let fontScale = 1;
  try {
    const saved = parseFloat(localStorage.getItem(SCALE_KEY));
    if (saved >= 0.85 && saved <= 1.28) fontScale = saved;
  } catch (e) { /* ignore */ }
  document.documentElement.style.setProperty("--reader-scale", String(fontScale));

  const chapters = PT.chapters.slice();
  let current = 0;
  let cardFilter = "all";

  const CHAPTER_LAB = {
    2: ["projectile", "Projectile & Aerodynamic Drag Simulator", "Test vacuum parabolas vs. quadratic air resistance and energy dissipation live."],
    3: ["orbits", "Keplerian & GR Orbit Simulator", "Vary orbital eccentricity and toggle General Relativistic perihelion precession."],
    5: ["oscillator", "RLC Resonance & Transient Lab", "Inspect step damping, Q-factor selectivity, and AC phase response."],
    6: ["optics", "Wave & Geometric Optics Lab", "Sweep wavelengths and aperture ratios across interference patterns."],
    8: ["oscillator", "Driven Damped Oscillator Lab", "Trace live phase-space portraits and amplitude resonance peaks."],
    10: ["thermo", "Carnot Cycle & Maxwell–Boltzmann Lab", "Animate reversible (P, V) cycles and molecular speed distributions."],
    11: ["thermo", "Quantum Gases & Stat Mech Lab", "Compare Fermi–Dirac, Bose–Einstein & Maxwell–Boltzmann occupations."],
    13: ["fields", "Electrostatic Field Lines & Equipotentials", "Place point charges and trace field lines + orthogonal equipotential contours."],
    14: ["fields", "Fields & Potential Explorer", "Explore interactive field geometry in real time."],
    16: ["optics", "Double-Slit & Grating Optics Lab", "See true spectral colors (380–750 nm) and Fraunhofer diffraction envelopes."],
    17: ["relativity", "Minkowski Spacetime & Lorentz Boost Lab", "Boost frames (x', ct'), watch light cones, and compare relativistic kinetic energy."],
    18: ["quantum", "Quantum Harmonic Oscillator & Tunneling Lab", "Watch barrier tunneling T(E/V₀) and oscillator superpositions live."],
    19: ["quantum", "Hydrogen Atom Orbitals Lab", "Explore 1s–3d radial probability distributions and spectral series."],
    29: ["orbits", "General Relativity & Schwarzschild Precession", "Toggle GR −GML²/(c²r³) curvature correction to watch rosette precession!"],
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function tidyTex(tex) {
    return M.tidyTex ? M.tidyTex(tex) : String(tex || "");
  }

  function inlineToRuns(str) {
    const parts = String(str || "").split(/(\$[^$]+\$)/g);
    const out = [];
    parts.forEach(function (p) {
      if (!p) return;
      if (p.length > 2 && p[0] === "$" && p[p.length - 1] === "$") {
        out.push({ k: "math", latex: p.slice(1, -1) });
      } else {
        out.push({ k: "text", v: p });
      }
    });
    return out;
  }

  function spacedRuns(runs) {
    return (runs || []).map(function (r, i, all) {
      if (!r || r.k !== "text") return r;
      let v = String(r.v == null ? "" : r.v);
      const prev = all[i - 1];
      const next = all[i + 1];
      const nextPunct = next && next.k === "math" && /^\s*[.,;:!?]\s*$/.test(String(next.latex || ""));
      if (prev && prev.k !== "text" && prev.k !== "br" && /^[A-Za-z0-9]/.test(v)) v = " " + v;
      if (prev && prev.k === "math" && /^[.,;:!?]/.test(v)) v = v.replace(/^\s+/, "");
      if (nextPunct) v = v.replace(/\s+$/, "");
      else if (next && next.k !== "text" && next.k !== "br" && /[A-Za-z0-9]$/.test(v)) v = v + " ";
      return Object.assign({}, r, { v: v });
    });
  }

  function renderRuns(runs) {
    if (!runs || !runs.length) return "";
    return spacedRuns(runs).map(function (r) {
      if (!r) return "";
      if (r.k === "br") return '<br class="run-break">';
      if (r.k === "text") {
        const t = esc(r.v);
        return r.b ? "<strong>" + t + "</strong>" : t;
      }
      const tex = tidyTex(r.latex);
      if (!tex) return "";
      if (/^\\bullet$/.test(tex.trim())) return '<span class="run-bullet" aria-hidden="true">•</span>';
      return '<span class="mx" data-tex="' + esc(tex) + '"></span>';
    }).join("");
  }

  function tierBadge(tier) {
    if (!tier) return "";
    const l = tier.toLowerCase();
    const cls = l.indexOf("grad") >= 0 ? "is-grad" : l.indexOf("under") >= 0 ? "is-undergrad" : "is-basic";
    return '<span class="diff-badge ' + cls + '">' + esc(tier) + "</span>";
  }

  function blockHTML(b, chNum) {
    switch (b.type) {
      case "para":
        return '<p class="prose">' + renderRuns(b.runs) + "</p>";
      case "bullet":
        return '<div class="bullet"><span class="mk" aria-hidden="true"></span><div class="tx prose">' + renderRuns(b.runs) + "</div></div>";
      case "display":
        return '<div class="display">' + renderRuns(b.runs) + "</div>";
      case "intuition":
        return '<aside class="ped-box ped-intuition" data-block-kind="theory">' +
          '<div class="ped-label">Intuition First</div>' +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "pitfall":
        return '<aside class="ped-box ped-pitfall" data-block-kind="pitfall">' +
          '<div class="ped-label">Common Pitfall Alert</div>' +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "law":
        return '<aside class="ped-box ped-law" data-block-kind="law">' +
          '<div class="ped-label">Fundamental Law · ' + esc(b.title || "Core Principle") + "</div>" +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "application":
        return '<aside class="ped-box ped-app" data-block-kind="theory">' +
          '<div class="ped-label">Real-World &amp; Research Application · ' + esc(b.title || "") + "</div>" +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "summary":
        return '<aside class="ped-box ped-summary" data-block-kind="theory">' +
          '<div class="ped-label">Chapter Mastery Summary</div>' +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "figure":
        return '<figure class="fig-plate" data-block-kind="figure" data-fig-src="' + esc(b.src) + '" data-fig-num="' + esc(b.num) + '">' +
          '<div class="fig-media" role="button" tabindex="0" aria-label="Zoom Figure ' + esc(b.num) + '">' +
            '<img src="' + esc(b.src) + '" alt="Figure ' + esc(b.num) + '">' +
            '<span class="fig-zoom-hint">Click to inspect full plate ↗</span>' +
          "</div>" +
          '<figcaption class="fig-caption"><strong>Figure ' + esc(b.num) + ':</strong> ' + renderRuns(b.caption) + "</figcaption>" +
          "</figure>";
      case "table":
        return '<div class="phys-table-wrap" data-block-kind="theory">' +
          '<div class="phys-table-cap">Table ' + esc(b.num) + ": " + renderRuns(b.caption) + "</div>" +
          '<table class="phys-table"><thead><tr>' +
          (b.headers || []).map((h) => "<th>" + renderRuns(h) + "</th>").join("") +
          "</tr></thead><tbody>" +
          (b.rows || []).map((row) => "<tr>" + row.map((cell) => "<td>" + renderRuns(cell) + "</td>").join("") + "</tr>").join("") +
          "</tbody></table></div>";
      case "example":
      case "problem":
        return cardHTML(b, chNum);
      default:
        return "";
    }
  }

  function cardHTML(b, chNum) {
    const isProb = b.type === "problem";
    const kindCls = isProb ? "prob" : "ex";
    const num = String(b.num || "").replace(/\./g, "-");
    const cardId = "p-ch" + chNum + "-" + b.type + "-" + num;
    const bodyId = "pb-" + b.type + "-" + num + "-" + Math.random().toString(36).slice(2, 6);
    const kids = b.children || [];
    const stmt = b.statement && b.statement.length ? b.statement : b.runs;

    const solHTML = kids.map(function (c) {
      if (c.type === "solution") {
        return '<div class="label">' + esc(c.label || "Solution") + "</div>" +
          '<div class="prose">' + renderRuns(c.runs) + "</div>";
      }
      return blockHTML(c, chNum);
    }).join("");

    const hasSol = kids.length > 0 && solHTML.trim().length > 0;
    const control = hasSol
      ? '<div class="tcard-control">' +
        '<button class="tcard-toggle" type="button" aria-expanded="false" aria-controls="' + bodyId + '">' +
        '<span class="toggle-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></span>' +
        '<span class="toggle-label">Show solution</span>' +
        '<span class="toggle-hint">step by step</span>' +
        "</button></div>"
      : "";

    const body = hasSol ? '<div class="tcard-solution" id="' + bodyId + '" hidden>' + solHTML + "</div>" : "";

    return '<section class="tcard ' + kindCls + '" id="' + cardId + '" data-card="1" data-card-kind="' + b.type +
      '" data-hide-label="Hide solution" data-show-label="Show solution">' +
      '<header class="tcard-head">' +
        '<span class="tcard-kind">' + (isProb ? "Problem" : "Worked Example") + "</span>" +
        (b.num ? '<span class="tcard-num">' + esc(b.num) + "</span>" : "") +
        (b.tier ? tierBadge(b.tier) : "") +
        '<h4 class="tcard-title">' + renderRuns(inlineToRuns(b.title || "")) + "</h4>" +
      "</header>" +
      '<div class="tcard-statement"><div class="prose">' + renderRuns(stmt) + "</div></div>" +
      control + body +
      "</section>";
  }

  function chapterHTML(ch) {
    const partObj = PT.parts[ch.part - 1];
    const partLbl = partObj ? ("Part " + partObj.roman) : "Appendix";
    const chLbl = typeof ch.num === "number" ? ("Chapter " + ch.num) : ("Appendix " + ch.num);

    const allBlocks = listAllBlocks(ch);
    const counts = {
      ex: allBlocks.filter((b) => b.type === "example").length,
      pr: allBlocks.filter((b) => b.type === "problem").length,
      law: allBlocks.filter((b) => b.type === "law").length,
      fig: allBlocks.filter((b) => b.type === "figure").length,
      pit: allBlocks.filter((b) => b.type === "pitfall").length
    };

    let html = '<header class="ch-head" id="ch' + ch.num + '">' +
      '<div class="ch-topline"><span class="vol-pill" style="background:var(--phys-soft);color:var(--phys);border-color:var(--phys-line)">' + partLbl + " · " + chLbl + " · " + esc(ch.level) + "</span>" +
      (ch.page ? '<span class="ch-page">PDF p. ' + ch.page + "</span>" : "") + "</div>" +
      "<h1>" + esc(ch.title) + "</h1>" +
      '<div class="ch-kpis">' +
        "<div><b>" + (ch.sections || []).length + "</b><span>sections</span></div>" +
        (counts.law ? "<div><b>" + counts.law + "</b><span>fundamental law" + (counts.law > 1 ? "s" : "") + "</span></div>" : "") +
        (counts.fig ? "<div><b>" + counts.fig + "</b><span>scientific plate</span></div>" : "") +
        (counts.ex ? "<div><b>" + counts.ex + "</b><span>worked examples</span></div>" : "") +
        (counts.pr ? "<div><b>" + counts.pr + "</b><span>graded problems</span></div>" : "") +
      "</div></header>";

    html += '<div class="ch-tools" role="toolbar" aria-label="Chapter view options">' +
      '<button class="chip' + (cardFilter === "all" ? " on" : "") + '" type="button" data-ch-filter="all">All</button>' +
      '<button class="chip' + (cardFilter === "theory" ? " on" : "") + '" type="button" data-ch-filter="theory">Theory &amp; Laws</button>' +
      (counts.ex ? '<button class="chip' + (cardFilter === "example" ? " on" : "") + '" type="button" data-ch-filter="example">Examples (' + counts.ex + ")</button>" : "") +
      (counts.pr ? '<button class="chip' + (cardFilter === "problem" ? " on" : "") + '" type="button" data-ch-filter="problem">Problems (' + counts.pr + ")</button>" : "") +
      '<div class="ch-tools-right">' +
        '<button class="font-btn" type="button" id="physFontDown" title="Decrease text size">A−</button>' +
        '<button class="font-btn" type="button" id="physFontUp" title="Increase text size">A+</button>' +
      "</div></div>";

    if (ch.intuitionBox) {
      html += blockHTML(ch.intuitionBox, ch.num);
    }
    if (ch.intro && ch.intro.length) {
      html += '<div class="sec-wrap" data-sec-wrap="intro"><div class="sec-body">' +
        ch.intro.map((b) => blockHTML(b, ch.num)).join("") +
        "</div></div>";
    }

    (ch.sections || []).forEach(function (sec) {
      const sid = "ch" + ch.num + "-" + String(sec.num).replace(/\./g, "-");
      html += '<div class="sec-wrap" data-sec-wrap="' + sid + '">' +
        '<section class="sec-head" id="' + sid + '">' +
          '<h2><span class="sno">' + esc(sec.num) + "</span>" + esc(sec.title) + "</h2>" +
          '<div class="rule"></div></section>' +
        '<div class="sec-body">' +
          (sec.blocks || []).map((b) => blockHTML(b, ch.num)).join("") +
        "</div></div>";
    });

    return html;
  }

  function listAllBlocks(ch) {
    const arr = (ch.intro || []).slice();
    (ch.sections || []).forEach((s) => arr.push.apply(arr, s.blocks || []));
    return arr;
  }

  function applyCardFilter() {
    const content = $("#physContent");
    if (!content) return;
    $$("[data-ch-filter]", content).forEach((btn) => {
      btn.classList.toggle("on", btn.getAttribute("data-ch-filter") === cardFilter);
    });
    const showAll = cardFilter === "all";
    $$(".sec-wrap", content).forEach(function (sw) {
      const body = $(".sec-body", sw);
      if (!body) return;
      let anyVisible = false;
      Array.prototype.forEach.call(body.children, function (child) {
        let vis = true;
        const kind = child.getAttribute("data-card-kind") || child.getAttribute("data-block-kind");
        if (!showAll) {
          if (cardFilter === "theory") vis = kind !== "example" && kind !== "problem";
          else if (cardFilter === "example") vis = kind === "example";
          else if (cardFilter === "problem") vis = kind === "problem";
        }
        child.classList.toggle("hide", !vis);
        if (vis) anyVisible = true;
      });
      sw.classList.toggle("hide", !anyVisible);
    });
  }

  function renderLabStrip(ch) {
    const host = $("#physChLab");
    if (!host) return;
    const info = CHAPTER_LAB[ch.num];
    if (!info) { host.innerHTML = ""; return; }
    host.innerHTML = '<aside class="ch-videos-strip">' +
      '<div><div class="eyebrow" style="color:var(--phys);margin-bottom:4px">Interactive Physics Lab</div>' +
      "<h4>" + esc(info[1]) + "</h4>" +
      "<p>" + esc(info[2]) + "</p></div>" +
      '<a class="btn btn-ghost btn-sm" href="physics-lab.html#' + info[0] + '">Launch instrument →</a></aside>';
  }

  function updateProgress() {
    const n = Object.keys(done).filter((k) => !!done[k]).length;
    const pct = Math.round((n / chapters.length) * 100);
    const ring = $("#physRing"), pctEl = $("#physRingPct"), tocProg = $("#physTocProgress");
    if (ring) ring.setAttribute("stroke-dashoffset", String(97.4 - (97.4 * pct) / 100));
    if (pctEl) pctEl.textContent = pct + "%";
    if (tocProg) {
      tocProg.innerHTML = "<span>" + n + " of " + chapters.length + " read (" + pct + "%)</span>" +
        '<div class="toc-progress-track"><div class="toc-progress-fill" style="width:' + pct + '%"></div></div>';
    }
    const ch = chapters[current];
    const mk = $("#physMarkRead");
    if (mk && ch) {
      const isDone = !!done[ch.num];
      mk.textContent = isDone ? "✓ Marked as read" : "Mark chapter read";
      mk.classList.toggle("btn-primary", isDone);
      mk.classList.toggle("btn-ghost", !isDone);
    }
  }

  function renderTOC() {
    const nav = $("#physTocNav");
    if (!nav) return;
    let html = "";
    PT.parts.forEach(function (part) {
      html += '<div class="toc-vol"><div class="toc-vol-head">Part ' + esc(part.roman) + " · " + esc(part.name) + "</div>";
      part.chapters.forEach(function (num) {
        const ch = chapters.find((c) => c.num === num);
        if (!ch) return;
        const isCur = chapters[current] && chapters[current].num === ch.num;
        html += '<a class="toc-ch' + (isCur ? " active" : "") + (done[ch.num] ? " done" : "") + '" href="#ch' + ch.num + '">' +
          '<span class="toc-no">' + String(ch.num).padStart(2, "0") + "</span>" +
          '<span class="toc-t">' + esc(ch.title) + "</span></a>";
      });
      html += "</div>";
    });
    // Appendices A & B
    html += '<div class="toc-vol"><div class="toc-vol-head">Appendices · Solutions &amp; Constants</div>';
    ["A", "B"].forEach(function (id) {
      const ch = chapters.find((c) => c.num === id);
      if (!ch) return;
      const isCur = chapters[current] && chapters[current].num === ch.num;
      html += '<a class="toc-ch' + (isCur ? " active" : "") + (done[ch.num] ? " done" : "") + '" href="#ch' + ch.num + '">' +
        '<span class="toc-no">' + id + "</span>" +
        '<span class="toc-t">' + esc(ch.title) + "</span></a>";
    });
    html += "</div>";
    nav.innerHTML = html;
  }

  function renderRail(ch) {
    const list = $("#physRailList");
    const stats = $("#physRailStats");
    if (list) {
      list.innerHTML = (ch.sections || []).map(function (s) {
        const sid = "ch" + ch.num + "-" + String(s.num).replace(/\./g, "-");
        return '<li><a href="#' + sid + '">' + esc(s.num + " " + s.title) + "</a></li>";
      }).join("");
    }
    if (stats) {
      const bl = listAllBlocks(ch);
      stats.innerHTML =
        "Sections: " + (ch.sections || []).length + "<br>" +
        "Examples: " + bl.filter((b) => b.type === "example").length + "<br>" +
        "Problems: " + bl.filter((b) => b.type === "problem").length + "<br>" +
        "Level: " + esc(ch.level);
    }
  }

  function showChapter(idx, anchorId) {
    if (idx < 0 || idx >= chapters.length) idx = 0;
    current = idx;
    const ch = chapters[idx];
    const host = $("#physContent");
    if (!host) return;
    host.innerHTML = chapterHTML(ch);
    if (M.renderMathIn) M.renderMathIn(host);
    applyCardFilter();
    renderLabStrip(ch);
    renderRail(ch);
    renderTOC();
    updateProgress();

    const prev = $("#physPrevCh"), next = $("#physNextCh");
    if (prev) prev.disabled = idx === 0;
    if (next) next.disabled = idx === chapters.length - 1;

    document.title = (typeof ch.num === "number" ? "Ch. " + ch.num : "Appendix " + ch.num) + " — " + ch.title + " · PHYSICA";

    if (anchorId) {
      const target = document.getElementById(anchorId);
      if (target) setTimeout(() => target.scrollIntoView({ behavior: "smooth", block: "start" }), 40);
    } else {
      window.scrollTo({ top: 0, behavior: "auto" });
    }
  }

  function parseHash() {
    const h = decodeURIComponent((location.hash || "").replace(/^#/, ""));
    if (!h) return { idx: 0, anchor: null };
    const m = h.match(/^(?:p-)?ch([AB]|\d+)(?:-(.+))?$/i);
    if (m) {
      const key = /^[AB]$/i.test(m[1]) ? m[1].toUpperCase() : parseInt(m[1], 10);
      const idx = chapters.findIndex((c) => c.num === key);
      if (idx >= 0) return { idx: idx, anchor: m[2] ? h : null };
    }
    return { idx: 0, anchor: null };
  }

  let allExpanded = false;
  function toggleAllSolutions() {
    allExpanded = !allExpanded;
    $$(".tcard-toggle", $("#physContent")).forEach(function (btn) {
      const sol = document.getElementById(btn.getAttribute("aria-controls"));
      if (!sol) return;
      btn.setAttribute("aria-expanded", allExpanded ? "true" : "false");
      sol.hidden = !allExpanded;
      const lbl = $(".toggle-label", btn);
      if (lbl) lbl.textContent = allExpanded ? "Hide solution" : "Show solution";
    });
    const b1 = $("#physToggleAll"), b2 = $("#physTocExpand");
    if (b1) b1.textContent = allExpanded ? "Collapse solutions" : "Expand solutions";
    if (b2) b2.textContent = allExpanded ? "Collapse all solutions" : "Expand all solutions";
  }

  function bindEvents() {
    const content = $("#physContent");
    if (content) {
      content.addEventListener("click", function (e) {
        const tbtn = e.target.closest(".tcard-toggle");
        if (tbtn) {
          const sol = document.getElementById(tbtn.getAttribute("aria-controls"));
          if (!sol) return;
          const open = tbtn.getAttribute("aria-expanded") !== "true";
          tbtn.setAttribute("aria-expanded", open ? "true" : "false");
          sol.hidden = !open;
          const lbl = $(".toggle-label", tbtn);
          if (lbl) lbl.textContent = open ? "Hide solution" : "Show solution";
          return;
        }
        const fbtn = e.target.closest("[data-ch-filter]");
        if (fbtn) {
          cardFilter = fbtn.getAttribute("data-ch-filter");
          applyCardFilter();
          return;
        }
        const fig = e.target.closest(".fig-media");
        if (fig && M.openLightbox) {
          const card = fig.closest(".fig-plate");
          const src = card.getAttribute("data-fig-src");
          const num = card.getAttribute("data-fig-num");
          const cap = $(".fig-caption", card);
          M.openLightbox(src, cap ? cap.innerHTML : "", "Figure " + num);
          return;
        }
        if (e.target.closest("#physFontDown")) {
          fontScale = Math.max(0.85, +(fontScale - 0.05).toFixed(2));
          document.documentElement.style.setProperty("--reader-scale", String(fontScale));
          try { localStorage.setItem(SCALE_KEY, String(fontScale)); } catch (err) {}
          return;
        }
        if (e.target.closest("#physFontUp")) {
          fontScale = Math.min(1.28, +(fontScale + 0.05).toFixed(2));
          document.documentElement.style.setProperty("--reader-scale", String(fontScale));
          try { localStorage.setItem(SCALE_KEY, String(fontScale)); } catch (err) {}
          return;
        }
      });
    }

    $("#physPrevCh").addEventListener("click", () => {
      if (current > 0) location.hash = "#ch" + chapters[current - 1].num;
    });
    $("#physNextCh").addEventListener("click", () => {
      if (current < chapters.length - 1) location.hash = "#ch" + chapters[current + 1].num;
    });
    $("#physMarkRead").addEventListener("click", () => {
      const ch = chapters[current];
      if (!ch) return;
      done[ch.num] = !done[ch.num];
      try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (e) {}
      renderTOC();
      updateProgress();
    });

    $("#physToggleAll").addEventListener("click", toggleAllSolutions);
    $("#physTocExpand").addEventListener("click", toggleAllSolutions);

    const toc = $("#physToc");
    const tocBtn = $("#physTocToggle");
    if (tocBtn && toc) {
      tocBtn.addEventListener("click", function () {
        const open = !toc.classList.contains("open");
        toc.classList.toggle("open", open);
        tocBtn.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }

    window.addEventListener("hashchange", function () {
      const p = parseHash();
      if (p.idx !== current) showChapter(p.idx, p.anchor);
      else if (p.anchor) {
        const el = document.getElementById(p.anchor);
        if (el) el.scrollIntoView({ behavior: "smooth" });
      }
      if (toc) toc.classList.remove("open");
    });

    document.addEventListener("keydown", function (e) {
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) return;
      if (e.key === "j" || e.key === "J") {
        if (current < chapters.length - 1) location.hash = "#ch" + chapters[current + 1].num;
      } else if (e.key === "k" || e.key === "K") {
        if (current > 0) location.hash = "#ch" + chapters[current - 1].num;
      } else if (e.key === "m" || e.key === "M") {
        $("#physMarkRead").click();
      }
    });
  }

  function init() {
    const p = parseHash();
    showChapter(p.idx, p.anchor);
    bindEvents();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
