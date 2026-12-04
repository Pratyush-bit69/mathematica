/* =======================================================================
   PHYSICA — Reference Atlas Controller
   5 modes: A–Z Concepts · Master Formula Sheet · CODATA & Operators
   Landmark Experiments · Zero-to-PhD Roadmap & Persistent Mastery Checklist
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const PG = window.PHYSICS_GLOSSARY;
  const M = window.Mathematica || window.ESBF || {};
  if (!PG) return;

  const MASTERY_KEY = "physica:mastery";
  let mastery = {};
  try { mastery = JSON.parse(localStorage.getItem(MASTERY_KEY) || "{}"); } catch (e) { mastery = {}; }

  let mode = "concepts";
  let filter = "";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function inlineTex(s) {
    return M.inlineTexHTML ? M.inlineTexHTML(s) : esc(s);
  }

  function runsHTML(runs) {
    return (runs || []).map(function (r) {
      if (r.k === "text") return r.b ? "<strong>" + esc(r.v) + "</strong>" : esc(r.v);
      if (r.k === "br") return "<br>";
      const tex = M.tidyTex ? M.tidyTex(r.latex) : String(r.latex || "");
      return '<span class="mx" data-tex="' + esc(tex) + '"></span>';
    }).join("");
  }

  function renderConcepts() {
    const host = $("#pgConcepts");
    if (!host) return;
    const list = (PG.concepts || []).filter(function (c) {
      if (!filter) return true;
      const body = (c.runs || []).map((r) => r.v || r.latex || "").join(" ");
      return (c.t + " " + body).toLowerCase().indexOf(filter) >= 0;
    });
    host.innerHTML =
      '<div class="g-cat-head"><h2>Encyclopedic A–Z Glossary (Ch. 61)</h2><span class="g-count">' + list.length + " concepts</span></div>" +
      '<div class="g-ledger">' +
      list.map(function (c) {
        return '<article class="g-entry card">' +
          '<div class="g-entry-head"><h3>' + esc(c.t) + "</h3>" +
          '<a class="g-entry-ch" href="physics-reader.html#ch' + c.ch + '">Ch. ' + c.ch + " →</a></div>" +
          "<p>" + runsHTML(c.runs) + "</p></article>";
      }).join("") + "</div>" +
      (list.length ? "" : '<div class="modal-empty">No concept matches “' + esc(filter) + '”.</div>');
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function renderFormulas() {
    const host = $("#pgFormulas");
    if (!host) return;
    const cats = {};
    (PG.formulas || []).forEach((f) => { (cats[f.cat] = cats[f.cat] || []).push(f); });
    const html = Object.keys(cats).map(function (cat) {
      const items = cats[cat].filter((f) => !filter || (f.t + " " + f.l + " " + f.note + " " + cat).toLowerCase().indexOf(filter) >= 0);
      if (!items.length) return "";
      return '<section class="g-cat">' +
        '<div class="g-cat-head"><h2>' + esc(cat) + '</h2><span class="g-count">' + items.length + " formulas</span></div>" +
        '<div class="formula-grid">' +
        items.map(function (f) {
          return '<article class="formula-card card">' +
            '<div class="g-entry-head" style="padding-right:64px"><h3>' + esc(f.t) + "</h3>" +
            '<a class="g-entry-ch" href="physics-reader.html#ch' + f.ch + '">Ch. ' + f.ch + "</a></div>" +
            '<button class="formula-copy" type="button" data-copy="' + esc(f.l) + '">Copy TeX</button>' +
            '<div class="fmath" data-tex="' + esc(f.l) + '"></div>' +
            '<p style="margin:6px 0 0;font-size:13px;color:var(--fg-mute)">' + inlineTex(f.note) + "</p></article>";
        }).join("") + "</div></section>";
    }).join("");
    host.innerHTML = html || '<div class="modal-empty">No formula matches “' + esc(filter) + '”.</div>';
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function renderConstants() {
    const host = $("#pgConstants");
    if (!host) return;
    const consts = (PG.constants || []).filter((r) => !filter || r.join(" ").toLowerCase().indexOf(filter) >= 0);
    const dim = (PG.dimensionless || []).filter((r) => !filter || r.join(" ").toLowerCase().indexOf(filter) >= 0);
    const greens = (PG.greensFunctions || []).filter((r) => !filter || r.join(" ").toLowerCase().indexOf(filter) >= 0);

    let html = '<div class="phys-table-wrap" style="margin-top:0">' +
      '<div class="phys-table-cap">Appendix B · Fundamental Physical Constants (CODATA / SI Exact Definitions)</div>' +
      '<table class="phys-table"><thead><tr><th>Quantity</th><th>Symbol</th><th>Value</th><th>SI Units</th></tr></thead><tbody>' +
      consts.map((r) => "<tr>" + r.map((c) => "<td>" + inlineTex(c) + "</td>").join("") + "</tr>").join("") +
      "</tbody></table></div>";

    html += '<div class="g-cat-head" style="margin-top:34px"><h2>Curvilinear Differential Operators &amp; Identities</h2></div>' +
      '<div class="formula-grid">' +
      (PG.curvilinear || []).map(function (cv) {
        return '<article class="formula-card card"><div class="g-entry-head"><h3>' + inlineTex(cv.name) + "</h3></div>" +
          '<div class="fmath" data-tex="' + esc(cv.grad) + '"></div>' +
          '<div class="fmath" data-tex="' + esc(cv.div) + '"></div>' +
          '<div class="fmath" data-tex="' + esc(cv.lap) + '"></div></article>';
      }).join("") +
      (PG.identities || []).map(function (id) {
        return '<article class="formula-card card"><div class="g-entry-head" style="padding-right:64px"><h3>' + esc(id.t) + "</h3></div>" +
          '<button class="formula-copy" type="button" data-copy="' + esc(id.l) + '">Copy TeX</button>' +
          '<div class="fmath" data-tex="' + esc(id.l) + '"></div></article>';
      }).join("") + "</div>";

    html += '<div class="phys-table-wrap" style="margin-top:34px">' +
      '<div class="phys-table-cap">Ch. 62.3 · The 15 Great Dimensionless Numbers of Physics</div>' +
      '<table class="phys-table"><thead><tr><th>Number</th><th>Definition</th><th>Physical Ratio / Transition</th></tr></thead><tbody>' +
      dim.map((r) => "<tr>" + r.map((c) => "<td>" + inlineTex(c) + "</td>").join("") + "</tr>").join("") +
      "</tbody></table></div>";

    html += '<div class="phys-table-wrap" style="margin-top:34px">' +
      '<div class="phys-table-cap">Ch. 62.2 · Master Table of Exact Green\'s Functions</div>' +
      '<table class="phys-table"><thead><tr><th>Equation / Operator</th><th>Exact Green\'s Function</th><th>Domain</th></tr></thead><tbody>' +
      greens.map((r) => "<tr>" + r.map((c) => "<td>" + inlineTex(c) + "</td>").join("") + "</tr>").join("") +
      "</tbody></table></div>";

    host.innerHTML = html;
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function renderExperiments() {
    const host = $("#pgExperiments");
    if (!host) return;
    const list = (PG.experiments || []).filter((ex) => !filter || (ex.year + " " + ex.name + " " + ex.measurement + " " + ex.impact).toLowerCase().indexOf(filter) >= 0);
    host.innerHTML =
      '<div class="g-cat-head"><h2>Landmark Experiments That Built Physics (1589–2019)</h2><span class="g-count">' + list.length + " experiments</span></div>" +
      '<div class="timeline-grid">' +
      list.map(function (ex) {
        return '<article class="timeline-card">' +
          '<div class="timeline-year">' + esc(ex.year) + "</div>" +
          "<div><h4>" + inlineTex(ex.name) + "</h4>" +
          "<p>" + inlineTex(ex.measurement) + "</p>" +
          '<div class="timeline-impact">Impact: ' + inlineTex(ex.impact) + "</div></div></article>";
      }).join("") + "</div>" +
      (list.length ? "" : '<div class="modal-empty">No experiment matches “' + esc(filter) + '”.</div>');
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function renderRoadmap() {
    const host = $("#pgRoadmap");
    if (!host) return;
    const rm = PG.roadmap || {};
    const stages = rm.stages || [];
    const cmds = rm.commandments || [];
    const parts = rm.checklistParts || [];
    const doneCount = parts.filter((p) => !!mastery[p.part]).length;

    let html = '<div class="g-cat-head"><h2>The Five-Stage Zero-to-PhD Learning Ladder (Ch. 63)</h2></div>' +
      '<div class="roadmap-grid">' +
      stages.map(function (st) {
        return '<article class="roadmap-stage">' +
          '<div class="roadmap-meta">' + esc(st[1]) + "</div>" +
          "<h3>" + esc(st[0]) + "</h3>" +
          '<p style="margin:6px 0;font-size:13.5px;color:var(--fg-mute)"><strong>Prerequisites:</strong> ' + esc(st[2]) + "</p>" +
          '<p style="margin:0;font-size:14px;color:var(--fg-soft)"><strong>Milestone:</strong> ' + esc(st[3]) + "</p></article>";
      }).join("") + "</div>";

    html += '<div class="g-cat-head" style="margin-top:36px"><h2>Part-by-Part Mastery Self-Assessment Checklist</h2>' +
      '<span class="g-count" id="masteryCount">' + doneCount + " / " + parts.length + " mastered</span></div>" +
      '<div class="mastery-checklist">' +
      parts.map(function (p) {
        const chk = !!mastery[p.part];
        return '<label class="mastery-item' + (chk ? " checked" : "") + '">' +
          '<input type="checkbox" data-mastery-part="' + esc(p.part) + '"' + (chk ? " checked" : "") + ">" +
          '<div><strong>Part ' + esc(p.part) + " · " + esc(p.title) + "</strong>" +
          '<div style="font-size:12.5px;color:var(--fg-mute)">' + esc(p.chapters) + " — " + esc(p.blurb) + "</div></div></label>";
      }).join("") + "</div>";

    html += '<div class="g-cat-head" style="margin-top:36px"><h2>Ten Commandments of Physics Problem Solving</h2></div>' +
      '<div class="g-ledger">' +
      cmds.map(function (c, i) {
        return '<article class="g-entry card"><div class="g-entry-head"><h3>' + (i + 1) + ". " + esc(c[0]) + "</h3></div>" +
          "<p>" + inlineTex(c[1]) + "</p></article>";
      }).join("") + "</div>";

    host.innerHTML = html;
    if (M.renderMathIn) M.renderMathIn(host);
  }

  function renderActive() {
    $("#pgConcepts").classList.toggle("hide", mode !== "concepts");
    $("#pgFormulas").classList.toggle("hide", mode !== "formulas");
    $("#pgConstants").classList.toggle("hide", mode !== "constants");
    $("#pgExperiments").classList.toggle("hide", mode !== "experiments");
    $("#pgRoadmap").classList.toggle("hide", mode !== "roadmap");

    if (mode === "concepts") renderConcepts();
    else if (mode === "formulas") renderFormulas();
    else if (mode === "constants") renderConstants();
    else if (mode === "experiments") renderExperiments();
    else if (mode === "roadmap") renderRoadmap();
  }

  function init() {
    $$("#pgModeTabs [data-pg-mode]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        mode = btn.getAttribute("data-pg-mode");
        $$("#pgModeTabs [data-pg-mode]").forEach((b) => b.classList.toggle("on", b === btn));
        renderActive();
      });
    });

    const search = $("#pgSearch");
    if (search) {
      search.addEventListener("input", function () {
        filter = search.value.trim().toLowerCase();
        renderActive();
      });
    }

    document.addEventListener("click", function (e) {
      const cp = e.target.closest("[data-copy]");
      if (cp && navigator.clipboard) {
        navigator.clipboard.writeText(cp.getAttribute("data-copy")).then(() => {
          const old = cp.textContent;
          cp.textContent = "Copied ✓";
          setTimeout(() => { cp.textContent = old; }, 1200);
        }).catch(() => {});
      }
    });

    document.addEventListener("change", function (e) {
      const chk = e.target.closest("[data-mastery-part]");
      if (!chk) return;
      const p = chk.getAttribute("data-mastery-part");
      mastery[p] = chk.checked;
      try { localStorage.setItem(MASTERY_KEY, JSON.stringify(mastery)); } catch (err) {}
      chk.closest(".mastery-item").classList.toggle("checked", chk.checked);
      const cnt = $("#masteryCount");
      if (cnt) {
        const total = (PG.roadmap && PG.roadmap.checklistParts || []).length;
        const doneN = Object.keys(mastery).filter((k) => !!mastery[k]).length;
        cnt.textContent = doneN + " / " + total + " mastered";
      }
    });

    renderActive();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
