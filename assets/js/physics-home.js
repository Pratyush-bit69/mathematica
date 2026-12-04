/* =======================================================================
   PHYSICA — Physics Compendium landing page controller
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const PT = window.PHYSICS_TREATISE;
  const M = window.Mathematica || window.ESBF || {};
  if (!PT) return;

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function runsHTML(runs) {
    return (runs || []).map(function (r) {
      if (r.k === "text") return r.b ? "<strong>" + esc(r.v) + "</strong>" : esc(r.v);
      if (r.k === "br") return "<br>";
      const tex = M.tidyTex ? M.tidyTex(r.latex) : String(r.latex || "");
      return '<span class="mx" data-tex="' + esc(tex) + '"></span>';
    }).join("");
  }

  function getRead() {
    try { return JSON.parse(localStorage.getItem("physica:read") || "{}"); }
    catch (e) { return {}; }
  }

  function renderStats() {
    const s = PT.meta.stats;
    const items = [
      [s.chapters, "Chapters"],
      [s.parts, "Parts (I–XVI)"],
      [s.figures, "Verified Plates"],
      [s.examples, "Worked Examples"],
      [s.problems, "Graded & Exam Problems"],
      [s.pages + "p", "PDF Compendium"]
    ];
    const strip = $("#physStatStrip");
    if (strip) {
      strip.innerHTML = items.map(function (i) {
        return '<div class="stat"><b>' + esc(String(i[0])) + "</b><span>" + esc(i[1]) + "</span></div>";
      }).join("");
    }
  }

  let partTrack = "all";
  function renderParts() {
    const grid = $("#partsGrid");
    if (!grid) return;
    const read = getRead();
    const list = PT.parts.filter(function (p) {
      return partTrack === "all" || p.track === partTrack;
    });
    grid.innerHTML = list.map(function (p) {
      const chObjs = p.chapters.map(function (num) {
        return PT.chapters.find(function (c) { return c.num === num; });
      }).filter(Boolean);
      const doneCount = chObjs.filter(function (c) { return !!read[c.num]; }).length;
      const pct = chObjs.length ? Math.round((doneCount / chObjs.length) * 100) : 0;

      const pills = chObjs.map(function (c) {
        return '<a class="part-ch-pill" href="physics-reader.html#ch' + c.num + '" title="' + esc(c.title) + '">' +
          '<b>Ch.' + c.num + "</b><span>" + esc(c.title.length > 34 ? c.title.slice(0, 33) + "…" : c.title) + "</span></a>";
      }).join("");

      return '<article class="part-card">' +
        '<div class="part-head">' +
          '<span class="part-num">Part ' + esc(p.roman) + "</span>" +
          '<span class="part-track">' + esc(p.track) + " · Ch. " + p.chapters[0] + "–" + p.chapters[p.chapters.length - 1] + "</span>" +
        "</div>" +
        "<h3>" + esc(p.name) + "</h3>" +
        '<p class="part-blurb">' + esc(p.blurb) + "</p>" +
        '<div class="part-ch-links">' + pills + "</div>" +
        '<div class="vol-progress" style="margin-top:auto"><span>' + doneCount + "/" + chObjs.length + ' read</span>' +
          '<div class="vol-progress-track"><div class="vol-progress-fill" style="width:' + pct + '%"></div></div>' +
          "<span>" + pct + "%</span></div>" +
        "</article>";
    }).join("");
  }

  let showAllPlates = false;
  function renderPlates() {
    const g = $("#physPlatesGrid");
    if (!g) return;
    const figs = PT.figures || [];
    const list = showAllPlates ? figs : figs.slice(0, 8);
    g.innerHTML = list.map(function (f, i) {
      const cap = runsHTML(f.caption);
      return '<article class="plate-card">' +
        '<div class="plate-card-img" role="button" tabindex="0" data-phys-zoom="' + i + '" aria-label="Zoom Figure ' + esc(f.num) + '">' +
          '<img src="' + esc(f.src) + '" alt="Figure ' + esc(f.num) + '" loading="lazy">' +
        "</div>" +
        '<div class="plate-card-body">' +
          '<div class="plate-card-meta"><span>Figure ' + esc(f.num) + '</span>' +
          '<a href="physics-reader.html#ch' + f.ch + '">Ch. ' + f.ch + " →</a></div>" +
          '<p class="plate-card-cap">' + cap + "</p>" +
        "</div></article>";
    }).join("");
    if (M.renderMathIn) M.renderMathIn(g);

    const meta = $("#physPlatesMeta");
    const btn = $("#physTogglePlates");
    if (meta) meta.textContent = "Showing " + list.length + " of " + figs.length + " verified scientific plates";
    if (btn) btn.textContent = showAllPlates ? "Show first 8 plates" : "Show all " + figs.length + " scientific plates";
  }

  let chFilter = "all";
  let chQuery = "";
  function renderChapters() {
    const grid = $("#physChapterGrid");
    const count = $("#physChCount");
    if (!grid) return;
    const read = getRead();
    const q = chQuery.trim().toLowerCase();

    const list = PT.chapters.filter(function (c) {
      if (chFilter === "1-4" && !(typeof c.num === "number" && c.part <= 4)) return false;
      if (chFilter === "5-8" && !(typeof c.num === "number" && c.part >= 5 && c.part <= 8)) return false;
      if (chFilter === "9-13" && !(typeof c.num === "number" && c.part >= 9 && c.part <= 13)) return false;
      if (chFilter === "14-16" && !(c.part >= 14 || typeof c.num === "string")) return false;
      if (q) {
        const hay = ("ch " + c.num + " " + c.title + " " + c.level + " " + (c.sections || []).map((s) => s.title).join(" ")).toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });

    if (count) count.textContent = list.length + " of " + PT.chapters.length + " entries";

    grid.innerHTML = list.map(function (c) {
      const lbl = typeof c.num === "number" ? ("Ch. " + String(c.num).padStart(2, "0")) : ("App. " + c.num);
      const isDone = !!read[c.num];
      const partObj = PT.parts[c.part - 1];
      return '<a class="ch-card' + (isDone ? " is-read" : "") + '" href="physics-reader.html#ch' + c.num + '">' +
        '<div class="ch-card-top"><span class="ch-card-num">' + lbl + '</span>' +
        '<span class="ch-card-vol">Part ' + (partObj ? partObj.roman : "XVI") + " · " + esc(c.level) + "</span></div>" +
        '<h4>' + esc(c.title) + "</h4>" +
        '<div class="ch-card-meta">' + (c.sections ? c.sections.length : 0) + " sections" +
        (isDone ? " · ✓ Read" : "") + "</div></a>";
    }).join("");
  }

  function renderSpecimen() {
    const host = $("#physLiveSample");
    if (!host) return;
    const ch1 = PT.chapters[0];
    if (!ch1) return;
    let html = "";
    if (ch1.intuitionBox) {
      html += '<aside class="ped-box ped-intuition" style="margin-top:0">' +
        '<div class="ped-label">Intuition First · Chapter 1</div>' +
        '<div class="prose">' + runsHTML(ch1.intuitionBox.runs) + "</div></aside>";
    }
    const sec1 = (ch1.sections || [])[0];
    if (sec1) {
      const law = (sec1.blocks || []).find(function (b) { return b.type === "law"; });
      const ex = (sec1.blocks || []).find(function (b) { return b.type === "example"; });
      if (law) {
        html += '<aside class="ped-box ped-law"><div class="ped-label">Fundamental Law · ' + esc(law.title) + '</div>' +
          '<div class="prose">' + runsHTML(law.runs) + "</div></aside>";
      }
      if (ex) {
        html += '<article class="tcard is-example"><div class="tcard-head"><span class="tkind">Worked Example ' + esc(ex.num) + '</span>' +
          '<h3 class="ttitle">' + esc(ex.title) + '</h3></div>' +
          '<div class="prose">' + runsHTML(ex.statement) + "</div>" +
          '<details class="fold"><summary>Show verified step-by-step solution</summary><div class="fold-body">' +
          (ex.children || []).map(function (c) { return '<div class="prose">' + runsHTML(c.runs) + "</div>"; }).join("") +
          "</div></details></article>";
      }
    }
    host.innerHTML = html;
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function bindEvents() {
    $$("[data-part-track]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        partTrack = btn.getAttribute("data-part-track");
        $$("[data-part-track]").forEach((b) => b.classList.toggle("on", b === btn));
        renderParts();
      });
    });

    const toggleBtn = $("#physTogglePlates");
    if (toggleBtn) {
      toggleBtn.addEventListener("click", function () {
        showAllPlates = !showAllPlates;
        renderPlates();
      });
    }

    const pg = $("#physPlatesGrid");
    if (pg) {
      pg.addEventListener("click", function (e) {
        const hit = e.target.closest("[data-phys-zoom]");
        if (!hit || !M.openLightbox) return;
        const figs = PT.figures || [];
        const f = figs[+hit.getAttribute("data-phys-zoom")];
        if (!f) return;
        M.openLightbox(f.src, runsHTML(f.caption), "Figure " + f.num + " · Chapter " + f.ch);
      });
    }

    $$("[data-phys-chfilter]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        chFilter = btn.getAttribute("data-phys-chfilter");
        $$("[data-phys-chfilter]").forEach((b) => b.classList.toggle("on", b === btn));
        renderChapters();
      });
    });

    const cs = $("#physChSearch");
    if (cs) {
      cs.addEventListener("input", function () {
        chQuery = cs.value;
        renderChapters();
      });
    }
  }

  function init() {
    renderStats();
    renderParts();
    renderPlates();
    renderChapters();
    renderSpecimen();
    bindEvents();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
