/* =======================================================================
   MATHEMATICA — treatise reader
   Renders chapter intros, symbol tables, all 12 visual plates, 74 tiers,
   21 theorems, 720 folded solutions, chapter filter, font scale & video links
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const T = window.TREATISE;
  if (!T) return;

  const M = window.Mathematica || {};
  const titleParts = M.titleParts || function (t) { return { title: String(t || ""), deck: "" }; };

  const DONE_KEY = "mathematica:read";
  const SCALE_KEY = "mathematica:scale";
  let done = {};
  try { done = JSON.parse(localStorage.getItem(DONE_KEY) || "{}"); } catch (e) { done = {}; }

  let fontScale = 1;
  try {
    const saved = parseFloat(localStorage.getItem(SCALE_KEY));
    if (saved >= 0.85 && saved <= 1.28) fontScale = saved;
  } catch (e) { /* ignore */ }
  document.documentElement.style.setProperty("--reader-scale", String(fontScale));

  const chapters = T.chapters.slice();
  let current = 0;
  let cardFilter = "all";

  // Map each chapter to its primary Video Curriculum Stage(s)
  const CHAPTER_STAGE = {
    0: [2, "Stage 2 · Foundational Algebra, Exponents & Proof Techniques"],
    1: [2, "Stage 2 · Foundational Algebra & Discrete Math"],
    2: [2, "Stage 2 · Foundational Algebra & Complex Plane"],
    3: [2, "Stage 2 · Sequences, Series, Proofs & Combinatorics"],
    4: [4, "Stage 4 · Linear Algebra & Matrix Factorizations"],
    5: [3, "Stage 3 · Analytic Geometry & Calculus"],
    6: [3, "Stage 3 · Limits, Derivatives & Taylor Series"],
    7: [3, "Stage 3 · Riemann Integration & Differential Equations"],
    8: [1, "Stage 1 · Complete Trigonometry Masterclass (11 Subtopics)"],
    9: [4, "Stage 4 · Vectors, Linear Transformations & LPP"],
    10: [5, "Stage 5 · Probability, Statistics & Bayes' Theorem"],
    11: [2, "Stage 2 · Algebra, Convexity & Complex Roots"],
    12: [3, "Stage 3 · Multivariable Calculus, Jacobians & Hessians"],
    13: [1, "Stage 1 · Trigonometry, Fourier & Hyperbolic Functions"],
    14: [4, "Stage 4 · Spectral Theory, SVD, PCA & Matrix Calculus"],
    15: [5, "Stage 5 · Distributions, CLT, Markov Chains & Entropy"],
    16: [6, "Stage 6 · Convex Optimization, KKT, SGD & Portfolio Math"],
    17: [7, "Stage 7 · Measure Theory, Itô Calculus & Black–Scholes"],
    18: [6, "Stage 6 & 7 · Newton Methods, PDE Grids & Monte Carlo"],
    19: [6, "Stage 6 · Backpropagation, Kernels & Deep Learning"],
    20: [7, "Stage 7 · Stochastic Control, Martingales & Execution"],
    21: [7, "Stage 7 · SDEs, Volatility Models & Quantitative Finance"],
    22: [8, "Stage 8 · Complete Stage 1–8 Video Curriculum & Synthesis"],
    23: [2, "Stage 2 · Proof Techniques, Modular Algebra & Discrete Foundations"],
    24: [2, "Stage 2 & 4 · Algebraic Structures, Symmetry & Linear Spaces"],
    25: [2, "Stage 2 & 4 · Combinatorics, Graphs & Spectral Laplacians"],
    26: [3, "Stage 3 & 7 · Rigorous Calculus, Measure Theory & Hilbert Spaces"],
    27: [1, "Stage 1 & 3 · Complex Plane, Euler Formula & Contour Integrals"],
    28: [3, "Stage 3 & 4 · Multivariable Geometry, Vector Calculus & Rotations"],
    29: [6, "Stage 6 & 7 · Optimization Duality, PDEs & Strategic Equilibria"],
    30: [7, "Stage 7.5 · Financial Time Series Econometrics (ARIMA, ARCH/GARCH & Kalman)"]
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  const KIND = {
    theorem: "Theorem", example: "Worked example", problem: "Problem",
    exam: "Final Exam", proof: "Proof", solution: "Solution"
  };

  const CARD = { theorem: 1, example: 1, problem: 1, exam: 1 };
  const STATEMENT_BLOCKS = { display: 1, para: 1, bullet: 1 };

  function tidyTex(tex) {
    return M.tidyTex ? M.tidyTex(tex) : String(tex || "");
  }

  function isWideMath(tex) {
    return String(tex || "").length > 90 ||
      /\\text\{[^{}]{50,}\}/.test(tex) ||
      /\\mathrm\{[^{}]{50,}\}/.test(tex);
  }

  function spacedRuns(runs) {
    return (runs || []).map(function (r, i, all) {
      if (!r || r.k !== "text") return r;
      let v = String(r.v == null ? "" : r.v);
      const prev = all[i - 1];
      const next = all[i + 1];
      const nextPunct = next && next.k === "math" &&
        /^\s*[.,;:!?]\s*$/.test(String(next.latex || ""));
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
      if (/^\\bullet$/.test(tex.trim())) {
        return '<span class="run-bullet" aria-hidden="true">•</span>';
      }
      return '<span class="mx" data-tex="' + esc(tex) + '"></span>';
    }).join("");
  }

  function hasText(runs) {
    return (runs || []).some(function (r) {
      return r.k === "text" && r.v && r.v.trim().length > 1;
    });
  }

  function trimDanglingPeriod(runs, followedByDisplay) {
    if (!followedByDisplay || !runs || !runs.length) return runs;
    const out = runs.slice();
    const last = out[out.length - 1];
    if (!last) return out;
    if (last.k === "math" && /^\s*\.\s*$/.test(tidyTex(last.latex))) {
      out.pop();
      return out;
    }
    if (last.k === "text") {
      const t = last.v.replace(/\s+\.\s*$/, "");
      if (t !== last.v) out[out.length - 1] = Object.assign({}, last, { v: t });
    }
    return out;
  }

  function blockHTML(b) {
    switch (b.type) {
      case "para":
        return '<p class="prose">' + renderRuns(b.runs) + "</p>";
      case "bullet":
        return '<div class="bullet"><span class="mk" aria-hidden="true"></span><div class="tx prose">' +
          renderRuns(b.runs) + "</div></div>";
      case "display":
        return '<div class="display">' + renderRuns(b.runs) + "</div>";
      case "tier":
        return '<div class="tier" data-tier="1"><span class="tier-mark" aria-hidden="true">§</span><span>' + esc(b.title) + "</span></div>";
      case "figure":
        return '<figure class="fig-plate" data-fig-src="' + esc(b.src) + '" data-fig-num="' + esc(b.num) + '">' +
          '<div class="fig-media" role="button" tabindex="0" aria-label="Zoom Figure ' + esc(b.num) + '">' +
            '<img src="' + esc(b.src) + '" alt="Figure ' + esc(b.num) + '" loading="lazy">' +
            '<span class="fig-zoom-hint">Click to inspect full plate ↗</span>' +
          "</div>" +
          '<figcaption class="fig-caption">' + renderRuns(b.caption) + "</figcaption>" +
          "</figure>";
      case "intuition":
        return '<aside class="ped-box ped-intuition">' +
          '<div class="ped-label">Plain-English Intuition</div>' +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "walkthrough":
        return '<aside class="ped-box ped-walk">' +
          '<div class="ped-label">Inline Worked Walkthrough</div>' +
          (b.title ? '<h4 class="ped-title">' + renderRuns(inlineToRuns(b.title)) + "</h4>" : "") +
          '<ol class="ped-steps">' +
          (b.steps || []).map(function (st, idx) {
            return '<li><span class="ped-step-no" aria-hidden="true">' + (idx + 1) + '</span>' +
              '<div class="prose ped-step-body">' + renderRuns(st) + "</div></li>";
          }).join("") +
          "</ol></aside>";
      case "pitfall":
        return '<aside class="ped-box ped-pitfall">' +
          '<div class="ped-label">Common Pitfall &amp; Sanity Check</div>' +
          '<div class="prose">' + renderRuns(b.runs) + "</div></aside>";
      case "proof":
        return '<div class="proof">' +
          (b.title ? '<div class="ptitle">' + renderRuns(inlineToRuns(b.title)) + "</div>" : "") +
          '<div class="prose">' + renderRuns(b.runs) + "</div></div>";
      case "solution":
        return '<div class="label">' + esc(b.label || "Solution") + "</div>" +
          '<div class="prose">' + renderRuns(b.runs) + "</div>";
      case "question":
      case "verify":
        return '<div class="label' + (b.type === "verify" ? " label-verify" : "") + '">' +
          esc(b.label || (b.type === "verify" ? "Verification" : "Question")) + "</div>" +
          '<div class="prose">' + renderRuns(b.runs) + "</div>";
      default:
        return "";
    }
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

  function cardParts(b) {
    const kids = b.children || [];
    let qIndex = -1;
    for (let i = 0; i < kids.length; i++) {
      if (kids[i].type === "question") { qIndex = i; break; }
    }

    let statement = b.runs || [];
    let lead = [];
    let restStart = 0;

    if (b.statement && b.statement.length) {
      statement = b.statement;
      restStart = qIndex >= 0 ? qIndex + 1 : 0;
      while (restStart < kids.length && STATEMENT_BLOCKS[kids[restStart].type]) {
        restStart++;
      }
    } else if (qIndex >= 0) {
      statement = kids[qIndex].runs || [];
      if (!hasText(statement) && hasText(b.runs)) statement = b.runs;
      lead = kids.slice(0, qIndex).filter(function (c) { return STATEMENT_BLOCKS[c.type]; });
      restStart = qIndex + 1;
      while (restStart < kids.length && STATEMENT_BLOCKS[kids[restStart].type]) {
        lead.push(kids[restStart]);
        restStart++;
      }
    } else {
      let i = 0;
      while (i < kids.length && STATEMENT_BLOCKS[kids[i].type]) {
        lead.push(kids[i]);
        i++;
      }
      restStart = i;
    }

    const solution = kids.slice(restStart).filter(function (c) {
      return c.type === "solution" || c.type === "proof" ||
        c.type === "verify" || c.type === "display" ||
        c.type === "para" || c.type === "bullet";
    });

    const leadHasDisplay = lead.some(function (c) { return c.type === "display"; });
    statement = trimDanglingPeriod(statement, leadHasDisplay);

    const hasSolution = solution.length > 0;
    const isProof = b.type === "theorem" || solution.some(function (c) { return c.type === "proof"; });

    return { statement: statement, lead: lead, solution: solution, hasSolution: hasSolution, isProof: isProof };
  }

  function solutionHTML(parts) {
    if (!parts.solution.length) return "";
    return parts.solution.map(function (c) {
      if (c.type === "solution" || c.type === "verify") {
        return '<div class="label' + (c.type === "verify" ? " label-verify" : "") + '">' +
          esc(c.label || (c.type === "verify" ? "Verification" : "Solution")) + "</div>" +
          '<div class="prose">' + renderRuns(c.runs) + "</div>";
      }
      return blockHTML(c);
    }).join("");
  }

  function cardHTML(b, chNum) {
    const kind = b.type === "exam" ? "exam" : b.type === "example" ? "ex" :
      b.type === "problem" ? "prob" : "theorem";
    const parts = cardParts(b);
    const num = String(b.num || "").replace(/\./g, "-");
    const titleId = "t-ch" + chNum + "-" + b.type + "-" + num;
    const bodyId = "b-" + b.type + "-" + num;
    const toggleLabel = parts.isProof ? "Show proof" : "Show solution";
    const hideLabel = parts.isProof ? "Hide proof" : "Hide solution";

    const statement =
      '<div class="tcard-statement">' +
      (parts.statement.length ? '<div class="prose">' + renderRuns(parts.statement) + "</div>" : "") +
      parts.lead.map(blockHTML).join("") +
      "</div>";

    const control = parts.hasSolution
      ? '<div class="tcard-control">' +
        '<button class="tcard-toggle" type="button" aria-expanded="false" aria-controls="' + bodyId + '">' +
        '<span class="toggle-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></span>' +
        '<span class="toggle-label">' + toggleLabel + "</span>" +
        '<span class="toggle-hint">' + (parts.isProof ? "in full" : "step by step") + "</span>" +
        "</button></div>"
      : "";

    const body = parts.hasSolution
      ? '<div class="tcard-solution" id="' + bodyId + '" hidden>' + solutionHTML(parts) + "</div>"
      : "";

    return '<section class="tcard ' + kind + '" id="' + titleId + '" data-card="1" data-card-kind="' + b.type +
      '" data-hide-label="' + hideLabel + '" data-show-label="' + toggleLabel + '">' +
      '<header class="tcard-head">' +
        '<span class="tcard-kind">' + (KIND[b.type] || b.type) + "</span>" +
        (b.num ? '<span class="tcard-num">' + esc(b.num) + "</span>" : "") +
        '<h4 class="tcard-title">' + renderRuns(inlineToRuns(b.title)) + "</h4>" +
      "</header>" +
      statement + control + body +
      "</section>";
  }

  function groupBlocks(blocks) {
    const out = [];
    for (let i = 0; i < blocks.length; i++) {
      const b = blocks[i];
      if (CARD[b.type]) {
        const kids = [];
        let j = i + 1;
        while (j < blocks.length && !CARD[blocks[j].type] &&
               blocks[j].type !== "section" && blocks[j].type !== "tier" &&
               blocks[j].type !== "figure" && blocks[j].type !== "intuition" &&
               blocks[j].type !== "walkthrough" && blocks[j].type !== "pitfall") {
          kids.push(blocks[j]);
          j++;
        }
        out.push({
          type: b.type, num: b.num, title: b.title, runs: b.runs,
          statement: b.statement, children: kids, open: b.open
        });
        i = j - 1;
      } else {
        out.push(b);
      }
    }
    return out;
  }

  function introHTML(ch) {
    let html = "";
    if (ch.introBox) {
      html += '<aside class="ch-intro-box">' +
        '<div class="ch-intro-label">First-Principles Motivation</div>' +
        "<h3>" + esc(ch.introBox.title) + "</h3>" +
        '<div class="prose">' + renderRuns(ch.introBox.runs) + "</div></aside>";
    }
    if (ch.symbolTable) {
      const st = ch.symbolTable;
      html += '<section class="sym-table-wrap" aria-label="' + esc(st.title) + '">' +
        '<div class="sym-table-head"><span>' + esc(st.title) + '</span><span>Chapter ' + ch.num + " Quick Reference</span></div>" +
        '<div class="sym-table-scroll"><table class="sym-table"><thead><tr>' +
        st.columns.map(function (col) { return "<th>" + esc(col) + "</th>"; }).join("") +
        "</tr></thead><tbody>" +
        st.rows.map(function (row) {
          return "<tr>" + row.map(function (cell, ci) {
            return '<td data-label="' + esc(st.columns[ci] || "") + '">' + renderRuns(cell) + "</td>";
          }).join("") + "</tr>";
        }).join("") +
        "</tbody></table></div></section>";
    }
    return html;
  }

  function chapterHTML(ch) {
    const vol = ["I", "II", "III", "IV", "V"][ch.volume - 1] || String(ch.volume);
    const tp = titleParts(ch.title);
    const counts = { ex: 0, pr: 0, th: 0, fig: 0 };
    (ch.sections || []).forEach(function (s) {
      (s.blocks || []).forEach(function (b) {
        if (b.type === "example") counts.ex++;
        else if (b.type === "problem" || b.type === "exam") counts.pr++;
        else if (b.type === "theorem") counts.th++;
        else if (b.type === "figure") counts.fig++;
      });
    });

    let html = '<header class="ch-head" id="ch' + ch.num + '">' +
      '<div class="ch-topline"><span class="vol-pill">Volume ' + vol + " · Chapter " + ch.num + "</span>" +
      (ch.page ? '<span class="ch-page">PDF p. ' + ch.page + "</span>" : "") + "</div>" +
      "<h1>" + esc(tp.title) + "</h1>" +
      (tp.deck ? '<p class="ch-deck">' + esc(tp.deck) + "</p>" : "") +
      '<div class="ch-kpis">' +
        "<div><b>" + (ch.sections || []).length + "</b><span>sections</span></div>" +
        (counts.th ? "<div><b>" + counts.th + "</b><span>formal proof" + (counts.th > 1 ? "s" : "") + "</span></div>" : "") +
        (counts.fig ? "<div><b>" + counts.fig + "</b><span>visual plate</span></div>" : "") +
        (counts.ex ? "<div><b>" + counts.ex + "</b><span>worked examples</span></div>" : "") +
        (counts.pr ? "<div><b>" + counts.pr + "</b><span>solved problems</span></div>" : "") +
      "</div></header>";

    // Filter + Font-size bar
    html += '<div class="ch-tools" role="toolbar" aria-label="Chapter view options">' +
      '<button class="chip' + (cardFilter === "all" ? " on" : "") + '" type="button" data-ch-filter="all">All</button>' +
      '<button class="chip' + (cardFilter === "theory" ? " on" : "") + '" type="button" data-ch-filter="theory">Theory &amp; Proofs</button>' +
      (counts.ex ? '<button class="chip' + (cardFilter === "example" ? " on" : "") + '" type="button" data-ch-filter="example">Examples (' + counts.ex + ")</button>" : "") +
      (counts.pr ? '<button class="chip' + (cardFilter === "problem" ? " on" : "") + '" type="button" data-ch-filter="problem">Problems (' + counts.pr + ")</button>" : "") +
      '<div class="ch-tools-right">' +
        '<button class="font-btn" type="button" id="fontDown" title="Decrease text size" aria-label="Decrease text size">A−</button>' +
        '<button class="font-btn" type="button" id="fontUp" title="Increase text size" aria-label="Increase text size">A+</button>' +
      "</div></div>";

    html += introHTML(ch);

    (ch.sections || []).forEach(function (sec) {
      const sid = "ch" + ch.num + "-" + sec.num.replace(/\./g, "-");
      const grouped = groupBlocks(sec.blocks || []);
      html += '<div class="sec-wrap" data-sec-wrap="' + sid + '">' +
        '<section class="sec-head" id="' + sid + '">' +
          '<h2><span class="sno">' + esc(sec.num) + "</span>" + esc(sec.title) + "</h2>" +
          '<div class="rule"></div></section>' +
        '<div class="sec-body">' + grouped.map(function (b) {
          if (CARD[b.type]) return cardHTML(b, ch.num);
          return blockHTML(b);
        }).join("") + "</div></div>";
    });

    return html;
  }

  function applyCardFilter() {
    const content = $("#content");
    if (!content) return;
    $$("[data-ch-filter]", content).forEach(function (btn) {
      btn.classList.toggle("on", btn.getAttribute("data-ch-filter") === cardFilter);
    });
    const showAll = cardFilter === "all";
    $$(".ch-intro-box, .sym-table-wrap", content).forEach(function (el) {
      el.classList.toggle("hide", !(showAll || cardFilter === "theory"));
    });
    $$(".sec-wrap", content).forEach(function (sw) {
      const body = $(".sec-body", sw);
      if (!body) return;
      let anyVisible = false;
      Array.prototype.forEach.call(body.children, function (child) {
        let vis = true;
        const kind = child.getAttribute("data-card-kind");
        if (!showAll) {
          if (cardFilter === "theory") {
            vis = !kind || kind === "theorem";
            if (child.hasAttribute("data-tier")) vis = false;
          } else if (cardFilter === "example") {
            vis = kind === "example";
          } else if (cardFilter === "problem") {
            vis = kind === "problem" || kind === "exam" || child.hasAttribute("data-tier");
          }
        }
        child.classList.toggle("hide", !vis);
        if (vis) anyVisible = true;
      });
      sw.classList.toggle("hide", !anyVisible);
    });
  }

  function renderVideosStrip(ch) {
    const host = $("#chVideos");
    if (!host) return;
    const info = CHAPTER_STAGE[ch.num];
    if (!info) { host.innerHTML = ""; return; }
    const stageNum = info[0];
    const label = info[1];
    const href = stageNum === 8 ? "curriculum.html#synthesis" : "curriculum.html#stage-" + stageNum;
    host.innerHTML = '<aside class="ch-videos-strip">' +
      '<div><div class="eyebrow" style="color:var(--accent-2);margin-bottom:4px">Part II · Paired Video Lectures</div>' +
      "<h4>" + esc(label) + "</h4>" +
      "<p>Watch curated visual intuition lectures and worked-problem videos mapped directly to Chapter " + ch.num + ".</p></div>" +
      '<a class="btn btn-ghost btn-sm" href="' + href + '">Open video stage →</a></aside>';
  }

  /* ------------------------------------------------------------- TOC */
  function updateTocProgress() {
    const box = $("#tocProgress");
    if (!box) return;
    const n = Object.keys(done).filter(function (k) { return !!done[k]; }).length;
    const pct = Math.round((n / chapters.length) * 100);
    box.innerHTML = "<span>" + n + " of " + chapters.length + " chapters read (" + pct + "%)</span>" +
      '<div class="toc-progress-track"><div class="toc-progress-fill" style="width:' + pct + '%"></div></div>';
  }

  function buildTOC() {
    const nav = $("#tocNav");
    let html = "";
    let lastVol = null;
    chapters.forEach(function (ch) {
      if (ch.volume !== lastVol) {
        lastVol = ch.volume;
        const v = T.volumes.filter(function (x) { return x.id === ch.volume; })[0];
        html += '<a class="vol">Volume ' + (v ? v.roman : ch.volume) + "</a>";
      }
      html += '<a href="#ch' + ch.num + '" data-ch="' + ch.num + '">' +
        '<span class="dot" aria-hidden="true"></span><span class="tno">' + ch.num + "</span>" +
        "<span>" + esc(titleParts(ch.title).title) + "</span></a>";
      (ch.sections || []).forEach(function (sec) {
        html += '<a class="sec" href="#ch' + ch.num + "-" + sec.num.replace(/\./g, "-") +
          '" data-sec="ch' + ch.num + "-" + sec.num.replace(/\./g, "-") + '">' +
          esc(sec.num) + " · " + esc(sec.title) + "</a>";
      });
    });
    nav.innerHTML = html;
    updateTocProgress();
  }

  function buildRail() {
    const list = $("#railList");
    const ch = chapters[current];
    if (!ch) return;
    list.innerHTML = (ch.sections || []).map(function (sec) {
      const sid = "ch" + ch.num + "-" + sec.num.replace(/\./g, "-");
      return '<li><a href="#' + sid + '" data-rail="' + sid + '">' +
        esc(sec.num) + " · " + esc(sec.title) + "</a></li>";
    }).join("");
    const counts = { ex: 0, pr: 0, th: 0, disp: 0, fig: 0 };
    (ch.sections || []).forEach(function (s) {
      (s.blocks || []).forEach(function (b) {
        if (b.type === "example") counts.ex++;
        else if (b.type === "problem" || b.type === "exam") counts.pr++;
        else if (b.type === "theorem") counts.th++;
        else if (b.type === "display") counts.disp++;
        else if (b.type === "figure") counts.fig++;
      });
    });
    $("#railStats").innerHTML =
      "<div>" + counts.ex + " worked examples</div>" +
      "<div>" + counts.pr + " solved problems</div>" +
      "<div>" + counts.th + " formal proof" + (counts.th === 1 ? "" : "s") + "</div>" +
      (counts.fig ? "<div>" + counts.fig + " visual plate</div>" : "") +
      "<div>" + counts.disp + " display equations</div>";
  }

  /* ------------------------------------------------------- navigation */
  function showChapter(idx, pushHash) {
    idx = Math.max(0, Math.min(chapters.length - 1, idx));
    current = idx;
    cardFilter = "all";
    const ch = chapters[idx];
    const content = $("#content");
    content.innerHTML = chapterHTML(ch);
    renderMath(content);
    renderVideosStrip(ch);
    syncAllLabels();
    buildRail();

    let activeTocLink = null;
    $$("[data-ch]").forEach(function (a) {
      const isCur = +a.getAttribute("data-ch") === ch.num;
      a.classList.toggle("active", isCur);
      a.classList.toggle("done", !!done[a.getAttribute("data-ch")]);
      if (isCur) activeTocLink = a;
    });
    // Auto-scroll left TOC so the active chapter sits comfortably in view
    if (activeTocLink && activeTocLink.scrollIntoView) {
      activeTocLink.scrollIntoView({ block: "center" });
    }

    $("#prevCh").disabled = idx === 0;
    $("#nextCh").disabled = idx === chapters.length - 1;
    $("#markRead").textContent = done[ch.num] ? "✓ Chapter read" : "Mark chapter read";
    const root = document.documentElement;
    const prevBehavior = root.style.scrollBehavior;
    root.style.scrollBehavior = "auto";
    window.scrollTo(0, 0);
    root.style.scrollBehavior = prevBehavior;
    if (pushHash !== false) {
      history.replaceState(null, "", "#ch" + ch.num);
    }
    document.title = "Ch. " + ch.num + " · " + titleParts(ch.title).title + " — MATHEMATICA";
  }

  function containWideMath(root) {
    if (!root) return;
    $$(".mx", root).forEach(function (el) {
      if (el.classList.contains("mx-wide")) return;
      if (el.closest(".display, .katex-display, .sym-table")) return;
      const host = el.parentElement;
      if (!host || !host.clientWidth) return;
      const rect = el.getBoundingClientRect();
      if (rect.width > host.clientWidth + 1) el.classList.add("mx-wide");
    });
  }

  function renderMath(root) {
    if (!window.katex) return;
    $$(".mx", root).forEach(function (el) {
      const tex = tidyTex(el.getAttribute("data-tex"));
      try {
        katex.render(tex, el, {
          throwOnError: false, displayMode: false, strict: false, trust: false
        });
        el.setAttribute("title", tex);
      } catch (e) { el.textContent = tex; }
    });
    containWideMath(root);
    $$(".display", root).forEach(function (d) {
      if (d.querySelector(".copy-tex")) return;
      const b = document.createElement("button");
      b.className = "copy-tex";
      b.type = "button";
      b.title = "Copy LaTeX";
      b.setAttribute("aria-label", "Copy the LaTeX of this equation");
      b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 012-2h8"/></svg>';
      b.addEventListener("click", function (e) {
        e.stopPropagation();
        const latex = collectLatex(d);
        copy(latex || d.textContent);
        b.classList.add("done");
        setTimeout(function () { b.classList.remove("done"); }, 1200);
      });
      d.appendChild(b);
    });
  }

  function collectLatex(node) {
    const els = node.querySelectorAll(".mx");
    let s = "";
    els.forEach(function (el) {
      const t = el.getAttribute("data-tex");
      s += (s ? " " : "") + t;
    });
    return s;
  }

  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(function () { fallback(text); });
    } else fallback(text);
  }
  function fallback(text) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
  }

  /* ------------------------------------------------------ interactions */
  function setCardOpen(card, open) {
    const btn = card.querySelector(".tcard-toggle");
    const body = card.querySelector(".tcard-solution");
    if (!btn || !body) return;
    card.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    body.hidden = !open;
    const label = card.getAttribute(open ? "data-hide-label" : "data-show-label");
    const text = btn.querySelector(".toggle-label");
    if (text) text.textContent = label || (open ? "Hide solution" : "Show solution");
    const icon = btn.querySelector(".toggle-icon");
    if (icon) icon.classList.toggle("is-open", open);
    if (open) containWideMath(card);
  }

  function syncAllLabels() {
    const cards = $$(".tcard");
    const allOpen = cards.length > 0 && !cards.some(function (c) {
      return c.querySelector(".tcard-solution") && !c.classList.contains("open");
    });
    const all = $("#toggleAll");
    const mobile = $("#tocExpand");
    if (all) all.textContent = allOpen ? "Collapse solutions" : "Expand solutions";
    if (mobile) {
      mobile.textContent = allOpen ? "Collapse all solutions" : "Expand all solutions";
      mobile.setAttribute("data-open", allOpen ? "true" : "false");
    }
  }

  function setAllCards(open) {
    $$(".tcard").forEach(function (card) { setCardOpen(card, open); });
    syncAllLabels();
  }

  function toggleAllCards() {
    const anyClosed = $$(".tcard").some(function (c) {
      return c.querySelector(".tcard-solution") && !c.classList.contains("open");
    });
    setAllCards(anyClosed);
  }

  function initCards() {
    document.addEventListener("click", function (e) {
      const btn = e.target.closest(".tcard-toggle");
      if (btn) {
        const card = btn.closest(".tcard");
        if (card) {
          setCardOpen(card, !card.classList.contains("open"));
          syncAllLabels();
        }
        return;
      }
      const fbtn = e.target.closest("[data-ch-filter]");
      if (fbtn) {
        cardFilter = fbtn.getAttribute("data-ch-filter");
        applyCardFilter();
        return;
      }
      if (e.target.closest("#fontUp")) {
        fontScale = Math.min(1.26, Math.round((fontScale + 0.08) * 100) / 100);
        document.documentElement.style.setProperty("--reader-scale", String(fontScale));
        try { localStorage.setItem(SCALE_KEY, String(fontScale)); } catch (err) { /* ignore */ }
        return;
      }
      if (e.target.closest("#fontDown")) {
        fontScale = Math.max(0.86, Math.round((fontScale - 0.08) * 100) / 100);
        document.documentElement.style.setProperty("--reader-scale", String(fontScale));
        try { localStorage.setItem(SCALE_KEY, String(fontScale)); } catch (err) { /* ignore */ }
        return;
      }
      const figMedia = e.target.closest(".fig-media");
      if (figMedia && M.openLightbox) {
        const fig = figMedia.closest(".fig-plate");
        if (fig) {
          const cap = $(".fig-caption", fig);
          const ch = chapters[current];
          M.openLightbox(
            fig.getAttribute("data-fig-src"),
            cap ? cap.innerHTML : "",
            "Figure " + fig.getAttribute("data-fig-num") + " · Chapter " + ch.num
          );
        }
      }
    });

    const all = $("#toggleAll");
    if (all) all.addEventListener("click", toggleAllCards);
    const mobile = $("#tocExpand");
    if (mobile) mobile.addEventListener("click", toggleAllCards);
  }

  /* ------------------------------------------------------ scroll spy */
  function initScrollSpy() {
    function onScroll() {
      const secs = $$(".sec-head");
      const tocSecs = $$("[data-sec]");
      const railSecs = $$("[data-rail]");
      const y = window.scrollY + 150;
      let active = null;
      secs.forEach(function (s) {
        if (!s.closest(".hide") && s.offsetTop <= y) active = s.id;
      });
      tocSecs.forEach(function (a) { a.classList.toggle("active", a.getAttribute("data-sec") === active); });
      railSecs.forEach(function (a) { a.classList.toggle("active", a.getAttribute("data-rail") === active); });

      const h = document.documentElement.scrollHeight - window.innerHeight;
      const p = h > 0 ? Math.min(1, window.scrollY / h) : 0;
      const C = 2 * Math.PI * 15.5;
      const ring = $("#ring");
      if (ring) ring.style.strokeDashoffset = String(C * (1 - p));
      $("#ringPct").textContent = Math.round(p * 100) + "%";
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    onScroll();
  }

  function parseHash() {
    const h = location.hash.replace("#", "");
    if (!h) return null;
    const m = h.match(/^ch(\d+)/);
    return m ? +m[1] : null;
  }

  function parseCardHash(hash) {
    const m = String(hash || "").match(/^#t-ch(\d+)-(theorem|example|problem|exam)-\S+$/);
    return m ? { ch: +m[1], id: hash.slice(1) } : null;
  }

  function scrollInstant(el) {
    const root = document.documentElement;
    const prev = root.style.scrollBehavior;
    root.style.scrollBehavior = "auto";
    el.scrollIntoView({ block: "start" });
    root.style.scrollBehavior = prev;
  }

  function revealHash(hash) {
    const el = document.getElementById(String(hash || "").replace(/^#/, ""));
    if (!el) return;
    if (el.classList.contains("tcard")) setCardOpen(el, true);
    setTimeout(function () { scrollInstant(el); }, 40);
  }

  function initTOC() {
    const toc = $("#toc");
    const toggle = $("#tocToggle");
    if (!toc || !toggle) return;
    const mq = window.matchMedia("(max-width: 900px)");
    const mobile = function () { return mq.matches; };

    function close(returnFocus) {
      if (!document.body.classList.contains("toc-open")) return;
      document.body.classList.remove("toc-open");
      toggle.setAttribute("aria-expanded", "false");
      if (mobile()) toc.setAttribute("aria-hidden", "true");
      if (returnFocus && mobile()) toggle.focus({ preventScroll: true });
    }

    toggle.addEventListener("click", function () {
      const open = !document.body.classList.contains("toc-open");
      document.body.classList.toggle("toc-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      if (mobile()) toc.setAttribute("aria-hidden", open ? "false" : "true");
    });

    toc.addEventListener("click", function (e) {
      if (e.target.closest("a") && mobile()) close(false);
    });
    document.addEventListener("click", function (e) {
      if (!document.body.classList.contains("toc-open")) return;
      if (e.target.closest("#toc") || e.target.closest("#tocToggle")) return;
      close(true);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("toc-open")) close(true);
    });

    function sync() {
      if (!mobile()) {
        document.body.classList.remove("toc-open");
        toc.removeAttribute("aria-hidden");
        toggle.setAttribute("aria-expanded", "false");
      } else if (!document.body.classList.contains("toc-open")) {
        toc.setAttribute("aria-hidden", "true");
        toggle.setAttribute("aria-expanded", "false");
      }
    }
    sync();
    if (mq.addEventListener) mq.addEventListener("change", sync);
    else if (mq.addListener) mq.addListener(sync);
  }

  function init() {
    buildTOC();
    initCards();

    const start = parseHash();
    const cardStart = parseCardHash(location.hash);
    let idx = 0;
    if (start !== null) {
      idx = chapters.findIndex(function (c) { return c.num === start; });
      if (idx < 0) idx = 0;
    } else if (cardStart) {
      idx = chapters.findIndex(function (c) { return c.num === cardStart.ch; });
      if (idx < 0) idx = 0;
    }
    showChapter(idx, false);
    initScrollSpy();
    initTOC();

    let resizeTimer = null;
    window.addEventListener("resize", function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { containWideMath($("#content")); }, 160);
    });

    if (cardStart) {
      revealHash(location.hash);
    } else if (/^#ch\d+-/.test(location.hash)) {
      const target = location.hash;
      setTimeout(function () {
        const el = document.querySelector(target);
        if (el) scrollInstant(el);
      }, 80);
    }

    $("#prevCh").addEventListener("click", function () { showChapter(current - 1); });
    $("#nextCh").addEventListener("click", function () { showChapter(current + 1); });
    $("#markRead").addEventListener("click", function () {
      const ch = chapters[current];
      if (done[ch.num]) delete done[ch.num]; else done[ch.num] = Date.now();
      try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (e) { /* ignore */ }
      $("#markRead").textContent = done[ch.num] ? "✓ Chapter read" : "Mark chapter read";
      $$("[data-ch]").forEach(function (a) {
        a.classList.toggle("done", !!done[a.getAttribute("data-ch")]);
      });
      updateTocProgress();
    });

    document.addEventListener("click", function (e) {
      const a = e.target.closest("a[href^='#ch']");
      if (!a) return;
      const href = a.getAttribute("href");
      e.preventDefault();
      const m = href.match(/^#ch(\d+)(?:-(.*))?$/);
      if (!m) return;
      const num = +m[1];
      const ci = chapters.findIndex(function (c) { return c.num === num; });
      if (ci < 0) return;
      if (ci !== current) {
        showChapter(ci, false);
        setTimeout(function () { jump(href); }, 60);
      } else {
        jump(href);
      }
    });

    function jump(href) {
      const el = document.querySelector(href);
      if (!el) return;
      el.scrollIntoView({ behavior: "smooth", block: "start" });
      if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "-1");
      el.focus({ preventScroll: true });
    }

    window.addEventListener("hashchange", function () {
      const card = parseCardHash(location.hash);
      if (card) {
        const ci = chapters.findIndex(function (c) { return c.num === card.ch; });
        if (ci >= 0) {
          if (ci !== current) showChapter(ci, false);
          setTimeout(function () { revealHash(location.hash); }, 60);
        }
        return;
      }
      const num = parseHash();
      if (num === null) return;
      const ci = chapters.findIndex(function (c) { return c.num === num; });
      if (ci >= 0 && ci !== current) showChapter(ci, false);
    });

    document.addEventListener("keydown", function (e) {
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) return;
      if (document.body.classList.contains("toc-open")) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.key === "j" || e.key === "ArrowRight") { showChapter(current + 1); }
      if (e.key === "k" || e.key === "ArrowLeft") { showChapter(current - 1); }
      if (e.key === "m") { $("#markRead").click(); }
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
