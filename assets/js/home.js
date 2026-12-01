/* =======================================================================
   MATHEMATICA — landing page controller
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const T = window.TREATISE;
  const C = window.CURRICULUM;
  const M = window.Mathematica || {};
  const titleParts = M.titleParts || function (t) { return { title: String(t || ""), deck: "" }; };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function getRead() {
    try { return JSON.parse(localStorage.getItem("mathematica:read") || "{}"); }
    catch (e) { return {}; }
  }

  function renderStats() {
    const s = T.meta.stats;
    const solved = s.problems + s.examples;
    const vids = C && C.meta && C.meta.stats ? C.meta.stats.videos : 149;
    const items = [
      [s.chapters, "Chapters"],
      [s.sections, "Sections"],
      [s.theorems, "Formal Proofs"],
      [s.figures || 12, "Visual Plates"],
      [solved, "Worked Solutions"],
      [vids, "Video Lectures"]
    ];
    const strip = $("#statStrip");
    if (strip) {
      strip.innerHTML = items.map(function (i) {
        return '<div class="stat"><b>' + Number(i[0]).toLocaleString() + "</b><span>" + i[1] + "</span></div>";
      }).join("");
    }
    const f = $("#footStats");
    if (f) f.textContent = s.chapters + " chapters · " + solved +
      " worked solutions · " + (s.figures || 12) + " visual plates · " + vids + " videos";
  }

  const VOLUME_OUTCOMES = {
    1: "Write clean proofs, work fluently in the complex plane, count without casework, and compute with matrices & determinants.",
    2: "Move between coordinates, conics and calculus, then solve bounded areas and first-order ODEs with confidence.",
    3: "Derive every trigonometric identity in two lines, reason in 3D vector spaces, solve LPs, and master Bayes & variance.",
    4: "Derive and implement the exact mathematics powering Transformers, Diffusion models, RLHF, Itô calculus, and options pricing.",
    5: "Master Number Theory & Cryptography, Abstract Algebra & Galois Theory, Spectral Graph Theory, Real & Complex Analysis, Manifolds, Lie Groups & Variations, PDEs, Game Theory, Time Series, Formal Logic, Lebesgue/Martingales/Causality, Algebraic Topology & Category Theory, and Computability, Gödel & Chaos."
  };

  function renderVolumes() {
    const g = $("#volumeGrid");
    if (!g) return;
    const read = getRead();
    g.innerHTML = T.volumes.map(function (v) {
      const all = v.chapters.map(function (c) {
        return T.chapters.filter(function (x) { return x.num === c; })[0];
      }).filter(Boolean);
      const sections = all.reduce(function (n, ch) { return n + (ch.sections || []).length; }, 0);
      const tally = { ex: 0, pr: 0, th: 0, fig: 0 };
      let doneCount = 0;
      all.forEach(function (ch) {
        if (read[ch.num]) doneCount++;
        (ch.sections || []).forEach(function (s) {
          (s.blocks || []).forEach(function (b) {
            if (b.type === "example") tally.ex++;
            else if (b.type === "problem" || b.type === "exam") tally.pr++;
            else if (b.type === "theorem") tally.th++;
            else if (b.type === "figure") tally.fig++;
          });
        });
      });
      const isSpan = v.id === 5;
      const shown = (isSpan || v.id === 1) ? all : all.slice(0, 4);
      const more = all.length - shown.length;
      const pct = all.length ? Math.round((doneCount / all.length) * 100) : 0;

      const rows = shown.map(function (ch) {
        const tp = titleParts(ch.title);
        return '<li><a href="reader.html#ch' + ch.num + '" title="' + esc(ch.title) + '">' +
          '<span class="vol-ch">' + String(ch.num).padStart(2, "0") + "</span>" +
          "<span>" + esc(tp.title) + "</span>" +
          '<span class="vol-arrow" aria-hidden="true">→</span></a></li>';
      }).join("");
      const moreRow = more > 0
        ? '<li class="vol-more"><a href="reader.html#ch' + all[shown.length].num + '">' +
          "+" + more + " more chapter" + (more > 1 ? "s" : "") + ' (Ch. ' + all[shown.length].num + "–" + all[all.length - 1].num + ") →</a></li>"
        : "";

      return '<article class="vol' + (isSpan ? " vol-span" : "") + '" id="vol-' + v.id + '">' +
        '<div class="vol-head">' +
          '<span class="vol-num">Vol. ' + v.roman + "</span>" +
          '<span class="vol-meta">Ch. ' + v.chapters[0] + "–" + v.chapters[v.chapters.length - 1] + " · " + sections + " sections</span>" +
        "</div>" +
        "<h3>" + esc(v.name) + "</h3>" +
        '<p class="vol-blurb">' + esc(v.blurb) + "</p>" +
        '<p class="vol-outcome"><b>Outcome</b><span>' + esc(VOLUME_OUTCOMES[v.id] || "") + "</span></p>" +
        '<ul class="vol-list">' + rows + moreRow + "</ul>" +
        '<div class="vol-progress"><span>' + doneCount + "/" + all.length + ' read</span>' +
          '<div class="vol-progress-track"><div class="vol-progress-fill" style="width:' + pct + '%"></div></div>' +
          "<span>" + pct + "%</span></div>" +
        '<div class="vol-foot">' +
          '<div class="vol-stats">' +
            "<span><b>" + tally.ex + "</b> examples</span>" +
            "<span><b>" + tally.pr + "</b> problems</span>" +
            (tally.th ? "<span><b>" + tally.th + "</b> proofs</span>" : "") +
            (tally.fig ? "<span><b>" + tally.fig + "</b> plates</span>" : "") +
          "</div>" +
          '<a class="vol-open" href="reader.html#ch' + v.chapters[0] + '">Read Volume ' + v.roman + " →</a>" +
        "</div></article>";
    }).join("");
  }

  /* --------------------------------------------------- visual plates */
  function runsHTML(runs) {
    return (runs || []).map(function (r) {
      if (r.k === "text") return r.b ? "<strong>" + esc(r.v) + "</strong>" : esc(r.v);
      if (r.k === "br") return "<br>";
      const tex = M.tidyTex ? M.tidyTex(r.latex) : String(r.latex || "");
      return '<span class="mx" data-tex="' + esc(tex) + '"></span>';
    }).join("");
  }

  function renderPlates() {
    const g = $("#platesGrid");
    if (!g) return;
    const figs = [];
    T.chapters.forEach(function (ch) {
      (ch.sections || []).forEach(function (sec) {
        (sec.blocks || []).forEach(function (b) {
          if (b.type === "figure") {
            figs.push({
              num: b.num,
              ch: ch.num,
              chTitle: titleParts(ch.title).title,
              sec: sec.num,
              src: b.src,
              caption: b.caption
            });
          }
        });
      });
    });

    let showAll = false;
    function paint() {
      const list = showAll ? figs : figs.slice(0, 6);
      g.innerHTML = list.map(function (f) {
        const capHtml = runsHTML(f.caption);
        return '<article class="plate-card">' +
          '<div class="plate-thumb" data-plate-zoom="' + f.num + '" tabindex="0" role="button" aria-label="Zoom Figure ' + f.num + '">' +
            '<img src="' + esc(f.src) + '" alt="Figure ' + f.num + ' — Chapter ' + f.ch + '">' +
          "</div>" +
          '<div class="plate-card-body">' +
            '<div class="plate-card-meta"><span>Figure ' + f.num + ' · Ch. ' + f.ch + "</span>" +
              '<a href="reader.html#ch' + f.ch + "-" + f.sec.replace(/\./g, "-") + '">Read §' + esc(f.sec) + " →</a></div>" +
            '<p class="plate-card-cap">' + capHtml + "</p>" +
          "</div></article>";
      }).join("");
      renderMath(g);
      const meta = $("#platesMeta");
      if (meta) meta.textContent = "Showing " + list.length + " of " + figs.length + " treatise plates";
      const btn = $("#togglePlates");
      if (btn) btn.textContent = showAll ? "Show fewer plates" : "Show all " + figs.length + " visual plates";
    }

    paint();
    const btn = $("#togglePlates");
    if (btn) {
      btn.addEventListener("click", function () {
        showAll = !showAll;
        paint();
      });
    }
    g.addEventListener("click", function (e) {
      const thumb = e.target.closest("[data-plate-zoom]");
      if (!thumb || !M.openLightbox) return;
      const n = parseInt(thumb.getAttribute("data-plate-zoom"), 10);
      const f = figs.filter(function (x) { return x.num === n; })[0];
      if (f) M.openLightbox(f.src, runsHTML(f.caption), "Figure " + f.num + " · Chapter " + f.ch + " — " + f.chTitle);
    });
  }

  /* -------------------------------------------------------- features */
  const FEATURES = [
    { tag: "Rigour", t: "Proof-driven throughout",
      d: "Every theorem states its hypotheses, proves its claim line by line, and is immediately reused across the next chapters.",
      m: "\\text{Theorem } 1.1:\\; (A\\cup B)^{c}=A^{c}\\cap B^{c}" },
    { tag: "Practice", t: "855 worked solutions across 4 tiers",
      d: "154 worked examples and 701 graded problems arranged from warm-up drills to pure math, quant & AI research extensions — every derivation included.",
      m: "B_{n+1}=\\sum_{k=0}^{n}\\binom{n}{k}B_k" },
    { tag: "Pedagogy", t: "Plain-English intuition & walkthroughs",
      d: "Every theory section opens with intuitive mental models, walks through a concrete numerical calculation step by step, and warns of common traps.",
      m: "\\forall\\text{ section}:\\; \\text{Intuition} \\to \\text{Proof} \\to \\text{Walkthrough}" },
    { tag: "Quant & AI", t: "Built for engineers & researchers",
      d: "Spectral SVD, KKT duality, AdamW, Markowitz, Kelly, Heston stochastic volatility, Dupire local vol, and Black–Scholes.",
      m: "\\frac{\\partial V}{\\partial t}+\\tfrac12\\sigma^2S^2\\frac{\\partial^2V}{\\partial S^2}+rS\\frac{\\partial V}{\\partial S}=rV" },
    { tag: "Part II", t: "Stage 1–8 video curriculum",
      d: "50 granular subtopics and 149 direct YouTube watch links pairing visual intuition lectures with step-by-step problem drills.",
      m: "\\text{Stages } 1\\text{–}7 \\;+\\; \\text{Stage } 8 \\text{ Synthesis}" },
    { tag: "Interactive", t: "8-instrument Math Lab",
      d: "Plot symbolic derivatives, compare quadrature rules, animate Adam vs. SGD, synthesize Fourier waves, and run Monte Carlo GBM.",
      m: "\\nabla_{\\theta} J = \\mathbb{E}\\!\\left[\\nabla_{\\theta}\\ln\\pi_\\theta(a\\mid s)\\,(Q - b)\\right]" }
  ];

  function renderFeatures() {
    const g = $("#featureGrid");
    if (!g) return;
    g.innerHTML = FEATURES.map(function (f, i) {
      return '<article class="feat">' +
        '<div class="feat-top"><span class="feat-no">' + String(i + 1).padStart(2, "0") + "</span>" +
        '<span class="feat-tag">' + esc(f.tag) + "</span></div>" +
        "<h3>" + esc(f.t) + "</h3><p>" + esc(f.d) + "</p>" +
        '<div class="fmath" data-tex="' + esc(f.m) + '"></div>' +
        "</article>";
    }).join("");
    renderMath(g);
  }

  function renderMath(root) {
    if (!window.katex) return;
    $$("[data-tex]", root || document).forEach(function (el) {
      const display = el.classList.contains("block") || !!el.closest(".fmath");
      try {
        katex.render(el.getAttribute("data-tex"), el, {
          throwOnError: false, displayMode: display, strict: false
        });
      } catch (e) { el.textContent = el.getAttribute("data-tex"); }
    });
  }

  /* --------------------------------------------------- chapter ledger */
  function renderChapters() {
    const g = $("#chapterGrid");
    if (!g) return;
    const read = getRead();
    const counts = {};
    T.chapters.forEach(function (c) {
      const n = { ex: 0, pr: 0, th: 0, fig: 0 };
      (c.sections || []).forEach(function (s) {
        (s.blocks || []).forEach(function (b) {
          if (b.type === "example") n.ex++;
          else if (b.type === "problem" || b.type === "exam") n.pr++;
          else if (b.type === "theorem") n.th++;
          else if (b.type === "figure") n.fig++;
        });
      });
      counts[c.num] = n;
    });

    function row(c) {
      const n = counts[c.num];
      const tp = titleParts(c.title);
      const first = (c.sections && c.sections[0]) ? c.sections[0].title : "";
      return '<a class="ch-card' + (read[c.num] ? " is-read" : "") + (c.num === 22 ? " ch-final" : "") +
        '" data-volume="' + c.volume + '" href="reader.html#ch' + c.num + '">' +
        '<span class="ch-num">' + String(c.num).padStart(2, "0") + "</span>" +
        '<span class="ch-vol">Vol. ' + ["I", "II", "III", "IV", "V"][c.volume - 1] + "</span>" +
        '<span class="ch-title-col"><h3>' + esc(tp.title) +
          (read[c.num] ? '<span class="ch-read">✓ read</span>' : "") + "</h3></span>" +
        '<span class="ch-desc">' + esc(first) + "</span>" +
        '<span class="ch-stats">' +
          "<span><b>" + c.sections.length + "</b> sec</span>" +
          (n.ex ? "<span><b>" + n.ex + "</b> ex</span>" : "") +
          (n.pr ? "<span><b>" + n.pr + "</b> prob</span>" : "") +
          (n.fig ? "<span><b>" + n.fig + "</b> fig</span>" : "") +
        "</span>" +
        '<span class="ch-go" aria-hidden="true">→</span></a>';
    }

    function paint(filter) {
      const list = T.chapters.filter(function (c) {
        return filter === "all" || String(c.volume) === filter;
      });
      g.innerHTML = list.map(row).join("");
      $("#chCount").textContent = list.length + " chapter" + (list.length === 1 ? "" : "s");
    }
    paint("all");

    $$(".ch-toolbar [data-vol]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        $$(".ch-toolbar .chip").forEach(function (b) { b.classList.remove("on"); });
        btn.classList.add("on");
        paint(btn.getAttribute("data-vol"));
      });
    });
  }

  /* --------------------------------------------------- live specimen */
  function renderSample() {
    const box = $("#liveSample");
    const detail = $("#featureDetail");
    if (!box) return;
    const ch = T.chapters[0];
    let th = null, ex = null, pr = null;
    (ch.sections || []).forEach(function (s) {
      (s.blocks || []).forEach(function (b) {
        if (b.type === "theorem" && !th) th = b;
        if (b.type === "example" && !ex) ex = b;
        if (b.type === "problem" && !pr) pr = b;
      });
    });

    function partsFor(b) {
      const kids = [];
      if (!b) return { statement: [], solution: [] };
      const sec = (ch.sections || []).filter(function (s) { return (s.blocks || []).indexOf(b) >= 0; })[0];
      if (sec) {
        const idx = sec.blocks.indexOf(b);
        for (let i = idx + 1; i < sec.blocks.length; i++) {
          const t = sec.blocks[i].type;
          if (["theorem", "example", "problem", "exam", "section", "tier", "figure"].indexOf(t) >= 0) break;
          kids.push(sec.blocks[i]);
        }
      }
      const q = kids.filter(function (k) { return k.type === "question"; })[0] || null;
      let statement = b.statement || (q ? q.runs : b.runs) || [];
      let inStatement = true;
      const solution = [];
      kids.forEach(function (k) {
        if (q && k === q) return;
        if (inStatement && (k.type === "display" || k.type === "para" || k.type === "bullet")) return;
        inStatement = false;
        solution.push(k);
      });
      return { statement: statement, solution: solution };
    }

    function sampleCard(b, kind) {
      if (!b) return "";
      const p = partsFor(b);
      const kindLabel = kind === "ex" ? "Worked example" : kind === "prob" ? "Problem" : "Theorem";
      const isProof = kind === "theorem";
      const showLabel = isProof ? "Show proof" : "Show solution";
      const hideLabel = isProof ? "Hide proof" : "Hide solution";
      const sol = p.solution.slice(0, 3);
      const id = "sample-" + kind;
      return '<article class="tcard ' + kind + ' sample-card" style="margin:0" data-show-label="' + showLabel +
        '" data-hide-label="' + hideLabel + '">' +
        '<header class="tcard-head">' +
          '<span class="tcard-kind">' + kindLabel + "</span>" +
          '<span class="tcard-num">' + esc(b.num) + "</span>" +
          '<h4 class="tcard-title">' + esc(b.title) + "</h4></header>" +
        '<div class="tcard-statement"><div class="prose">' + runsHTML(p.statement) + "</div></div>" +
        (sol.length
          ? '<div class="tcard-control"><button class="tcard-toggle" type="button" aria-expanded="false" aria-controls="' + id + '-body">' +
              '<span class="toggle-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></span>' +
              '<span class="toggle-label">' + showLabel + "</span>" +
              '<span class="toggle-hint">' + (isProof ? "in full" : "step by step") + "</span></button></div>" +
            '<div class="tcard-solution" id="' + id + '-body" hidden>' +
            sol.map(function (c) {
              if (c.type === "solution" || c.type === "verify") {
                return '<div class="label">' + esc(c.label || "Solution") + "</div>" +
                  '<div class="prose">' + runsHTML(c.runs) + "</div>";
              }
              if (c.type === "proof") {
                return '<div class="proof"><div class="prose">' + runsHTML(c.runs) + "</div></div>";
              }
              if (c.type === "display") return '<div class="display">' + runsHTML(c.runs) + "</div>";
              return '<div class="prose">' + runsHTML(c.runs) + "</div>";
            }).join("") + "</div>"
          : "") +
        "</article>";
    }

    const cardsData = [
      { label: "Theorem 1.1", html: sampleCard(th, "theorem") },
      { label: "Worked Example 1.1", html: sampleCard(ex, "ex") },
      { label: "Problem 1.1", html: sampleCard(pr, "prob") }
    ].filter(function (c) { return !!c.html; });

    box.innerHTML =
      '<div class="sample-tabs" role="tablist" aria-label="Live treatise specimen">' +
      cardsData.map(function (c, i) {
        return '<button class="sample-tab' + (i === 1 ? " on" : "") + '" type="button" role="tab" data-sample-tab="' + i + '" aria-selected="' + (i === 1) + '">' + c.label + "</button>";
      }).join("") +
      "</div>" +
      '<div class="sample-stack">' + cardsData.map(function (c) { return c.html; }).join("") + "</div>" +
      '<div class="sample-foot"><span>Chapter 1 · 6 sections · 36 worked solutions</span>' +
      '<a href="reader.html#ch1">Open full chapter →</a></div>';
    renderMath(box);

    const cards = $$(".sample-card", box);
    const tabs = $$(".sample-tab", box);
    function selectSample(i) {
      cards.forEach(function (card, j) { card.hidden = j !== i; });
      tabs.forEach(function (tab, j) {
        const on = j === i;
        tab.classList.toggle("on", on);
        tab.setAttribute("aria-selected", on ? "true" : "false");
      });
    }
    selectSample(Math.min(1, cards.length - 1));

    box.addEventListener("click", function (e) {
      const tab = e.target.closest("[data-sample-tab]");
      if (tab) { selectSample(parseInt(tab.getAttribute("data-sample-tab"), 10)); return; }
      const btn = e.target.closest(".tcard-toggle");
      if (!btn) return;
      const card = btn.closest(".tcard");
      const body = document.getElementById(btn.getAttribute("aria-controls"));
      if (!card || !body) return;
      const open = body.hidden;
      body.hidden = !open;
      card.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      const label = btn.querySelector(".toggle-label");
      if (label) label.textContent = card.getAttribute(open ? "data-hide-label" : "data-show-label");
      const icon = btn.querySelector(".toggle-icon");
      if (icon) icon.classList.toggle("is-open", open);
      if (open) renderMath(body);
    });

    if (detail) {
      detail.innerHTML =
        '<div class="eyebrow">Pedagogy</div>' +
        '<h3 class="how-title">A reader built for solving, not skimming.</h3>' +
        '<div class="how-list">' +
        [
          ["Statements stay visible", "Every problem statement is printed in full. Only the derivation folds away — so you can test yourself before checking a single step."],
          ["Four explicit tiers", "Warm-up drills → core applied problems → olympiad & interview challenges → PhD AI & quant research extensions."],
          ["Copy any equation", "Every display formula is live KaTeX. Hover to copy clean LaTeX directly to your paper or notes."],
          ["Local progress & print edition", "Reading progress, chapter completions, font scale, and curriculum checkmarks persist locally — and Print auto-expands every proof."]
        ].map(function (f) {
          return '<div class="how-row"><h3>' + f[0] + "</h3><p>" + f[1] + "</p></div>";
        }).join("") +
        "</div>";
    }
  }

  function init() {
    if (!T) return;
    renderStats();
    renderVolumes();
    renderPlates();
    renderFeatures();
    renderChapters();
    renderSample();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
