/* =======================================================================
   MATHEMATICA — KaTeX-typeset glossary, formula sheet & theorem index
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const G = window.GLOSSARY;
  const T = window.TREATISE;
  const M = window.Mathematica || {};

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function inlineTex(s) {
    return M.inlineTexHTML ? M.inlineTexHTML(s) : esc(s);
  }

  let mode = "terms";
  let filter = "";

  function renderMath(root) {
    if (!window.katex) return;
    $$("[data-tex]", root).forEach(function (el) {
      const display = el.classList.contains("block") || !!el.closest(".fmath");
      try {
        katex.render(el.getAttribute("data-tex"), el,
          { throwOnError: false, displayMode: display, strict: false });
      } catch (e) { el.textContent = el.getAttribute("data-tex"); }
    });
  }

  function renderTerms() {
    const cats = {};
    G.core.forEach(function (e) { (cats[e.c] = cats[e.c] || []).push(e); });
    const order = Object.keys(cats);
    const html = order.map(function (c) {
      const items = cats[c].filter(function (e) {
        return !filter ||
          (e.t + " " + e.d + " " + e.c).toLowerCase().indexOf(filter) >= 0;
      });
      if (!items.length) return "";
      return '<section class="g-cat">' +
        '<div class="g-cat-head"><h2>' + esc(c) + '</h2><span class="g-count">' + items.length + " entries</span></div>" +
        '<div class="g-ledger">' +
        items.map(function (e) {
          return '<article class="g-entry card">' +
            '<div class="g-entry-head"><h3>' + inlineTex(e.t) + "</h3>" +
            (e.ch ? '<a class="g-entry-ch" href="reader.html#ch' + e.ch + '">Ch. ' + e.ch + " →</a>" : "") +
            "</div>" +
            "<p>" + inlineTex(e.d) + "</p></article>";
        }).join("") + "</div></section>";
    }).join("");
    const host = $("#gTerms");
    host.innerHTML = html || '<div class="modal-empty">No concept matches “' + esc(filter) + '”.</div>';
    renderMath(host);
  }

  function renderFormulas() {
    const cats = {};
    G.formulas.forEach(function (f) {
      const cat = f.cat || "Master Identities";
      (cats[cat] = cats[cat] || []).push(f);
    });
    const order = Object.keys(cats);
    const html = order.map(function (cat) {
      const items = cats[cat].filter(function (f) {
        return !filter || (f.t + " " + f.l + " " + cat).toLowerCase().indexOf(filter) >= 0;
      });
      if (!items.length) return "";
      return '<section class="g-cat">' +
        '<div class="g-cat-head"><h2>' + esc(cat) + '</h2><span class="g-count">' + items.length + " formulas</span></div>" +
        '<div class="formula-grid">' +
        items.map(function (f) {
          return '<article class="formula-card card">' +
            '<div class="g-entry-head" style="padding-right:64px"><h3>' + inlineTex(f.t) + "</h3>" +
            (f.ch ? '<a class="g-entry-ch" href="reader.html#ch' + f.ch + '">Ch. ' + f.ch + "</a>" : "") +
            "</div>" +
            '<button class="formula-copy" type="button" data-copy="' + esc(f.l) + '">Copy TeX</button>' +
            '<div class="fmath" data-tex="' + esc(f.l) + '"></div></article>';
        }).join("") + "</div></section>";
    }).join("");
    const host = $("#gFormulas");
    host.innerHTML = html || '<div class="modal-empty">No formula matches “' + esc(filter) + '”.</div>';
    renderMath(host);
  }

  function renderTheorems() {
    const out = [];
    T.chapters.forEach(function (ch) {
      (ch.sections || []).forEach(function (sec) {
        (sec.blocks || []).forEach(function (b) {
          if (b.type !== "theorem") return;
          out.push({ ch: ch.num, sec: sec.num, num: b.num, title: b.title });
        });
      });
    });
    const items = out.filter(function (t) {
      return !filter || (t.num + " " + t.title + " chapter " + t.ch).toLowerCase().indexOf(filter) >= 0;
    });
    const host = $("#gTheorems");
    host.innerHTML =
      '<div class="g-cat-head" style="margin-bottom:0"><h2>All ' + out.length + ' Formal Theorems</h2>' +
      '<span class="g-count">Click any theorem to open its proof</span></div>' +
      '<div class="g-theorem-list">' +
      items.map(function (t) {
        const slug = String(t.num || "0").replace(/\./g, "-");
        return '<a class="g-theorem card" href="reader.html#t-ch' + t.ch + "-theorem-" + slug + '">' +
          '<div class="tmeta">THEOREM ' + esc(t.num) + " · CH. " + t.ch + "</div>" +
          "<h3>" + inlineTex(t.title) + "</h3>" +
          '<div class="tsec">Section ' + esc(t.sec) + " →</div></a>";
      }).join("") + "</div>" +
      (items.length ? "" : '<div class="modal-empty">No theorem matches “' + esc(filter) + '”.</div>');
    renderMath(host);
  }

  function copyText(text, btn) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(function () {});
    }
    btn.textContent = "Copied ✓";
    btn.classList.add("done");
    setTimeout(function () {
      btn.textContent = "Copy TeX";
      btn.classList.remove("done");
    }, 1200);
  }

  function init() {
    renderTerms();
    renderFormulas();
    renderTheorems();

    $("#gFormulas").addEventListener("click", function (e) {
      const btn = e.target.closest("[data-copy]");
      if (!btn) return;
      copyText(btn.getAttribute("data-copy"), btn);
    });

    $$("[data-mode]").forEach(function (b) {
      b.addEventListener("click", function () {
        $$("[data-mode]").forEach(function (x) {
          x.classList.remove("on");
          x.setAttribute("aria-pressed", "false");
        });
        b.classList.add("on");
        b.setAttribute("aria-pressed", "true");
        mode = b.getAttribute("data-mode");
        $("#gTerms").classList.toggle("hide", mode !== "terms");
        $("#gFormulas").classList.toggle("hide", mode !== "formulas");
        $("#gTheorems").classList.toggle("hide", mode !== "theorems");
        if (mode === "terms") renderTerms();
        else if (mode === "formulas") renderFormulas();
        else renderTheorems();
      });
      b.setAttribute("aria-pressed", b.classList.contains("on") ? "true" : "false");
    });

    $("#gSearch").addEventListener("input", function (e) {
      filter = e.target.value.trim().toLowerCase();
      if (mode === "terms") renderTerms();
      else if (mode === "formulas") renderFormulas();
      else renderTheorems();
    });
    $("#gSearch").addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        e.target.value = "";
        filter = "";
        if (mode === "terms") renderTerms();
        else if (mode === "formulas") renderFormulas();
        else renderTheorems();
      }
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
