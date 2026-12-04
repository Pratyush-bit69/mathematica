#!/usr/bin/env python3
"""Compile the complete 5-Volume MATHEMATICA Treatise into a publication-grade PDF book.

Uses Node + local vendored KaTeX to pre-render all mathematical expressions into
static crisp SVG/HTML markup, then uses Playwright Chromium to lay out A4 pages
with fine-press serif typography, running headers/footers, and all 16 visual plates.
"""
import html
import json
import os
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "assets", "pdf")
OUT_PDF = os.path.join(OUT_DIR, "TheUnabridgedEncyclopediaofMathematics.pdf")
HTML_PATH = "/tmp/mathematica_book_print.html"
KA_TASK = "/tmp/mathematica_book_prerender.js"

NODE_RENDERER = r"""
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const ROOT = process.argv[2];
const katex = require(path.join(ROOT, "assets", "katex", "katex.min.js"));

function loadGlobal(file, varName) {
  const ctx = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROOT, "assets", "data", file), "utf8"), ctx);
  return ctx.window[varName];
}

const T = loadGlobal("treatise.js", "TREATISE");
const G = loadGlobal("glossary.js", "GLOSSARY");

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function tidyTex(tex) {
  let s = String(tex || "").trim();
  // Clean common Unicode math artifacts into LaTeX if present
  s = s.replace(/Ω/g, "\\Omega");
  return s;
}

function renderTex(tex, displayMode) {
  const clean = tidyTex(tex);
  try {
    return katex.renderToString(clean, {
      throwOnError: false,
      displayMode: !!displayMode,
      strict: false,
      trust: false
    });
  } catch (e) {
    return "<code>" + esc(clean) + "</code>";
  }
}

function inlineTex(str) {
  const parts = String(str || "").split(/(\$[^$]+\$)/g);
  return parts.map(function (p) {
    if (!p) return "";
    if (p.length > 2 && p[0] === "$" && p[p.length - 1] === "$") {
      return renderTex(p.slice(1, -1), false);
    }
    return esc(p);
  }).join("");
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

function renderRuns(runs, displayMode) {
  return spacedRuns(runs).map(function (r) {
    if (!r) return "";
    if (r.k === "br") return "<br>";
    if (r.k === "text") {
      const t = esc(r.v);
      return r.b ? "<strong>" + t + "</strong>" : t;
    }
    const tex = tidyTex(r.latex);
    if (/^\\bullet$/.test(tex)) return '<span class="run-bullet">&bull;</span>';
    return renderTex(tex, displayMode);
  }).join("");
}

function titleParts(t) {
  const parts = String(t || "").split(/\s*—\s*|\s*:\s*(?=Complete|From)/);
  return { title: parts[0] || String(t || ""), deck: parts.slice(1).join(" — ") };
}

const CARD = { theorem: 1, example: 1, problem: 1, exam: 1 };
const KIND = { theorem: "THEOREM", example: "WORKED EXAMPLE", problem: "PROBLEM", exam: "FINAL EXAM" };

function groupBlocks(blocks) {
  const out = [];
  for (let i = 0; i < (blocks || []).length; i++) {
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
      out.push(Object.assign({}, b, { children: kids }));
      i = j - 1;
    } else {
      out.push(b);
    }
  }
  return out;
}

function blockHTML(b) {
  switch (b.type) {
    case "para":
      return '<p class="prose">' + renderRuns(b.runs, false) + "</p>";
    case "bullet":
      return '<div class="bullet"><span class="mk">&bull;</span><div class="tx prose">' + renderRuns(b.runs, false) + "</div></div>";
    case "display":
      return '<div class="display">' + renderRuns(b.runs, false) + "</div>";
    case "tier":
      return '<div class="tier"><span class="tier-mark">&sect;</span> ' + esc(b.title) + "</div>";
    case "figure":
      return '<figure class="fig-plate">' +
        '<img src="file://' + ROOT + '/' + esc(b.src) + '" alt="Figure ' + esc(b.num) + '">' +
        '<figcaption class="fig-caption">' + renderRuns(b.caption, false) + "</figcaption></figure>";
    case "intuition":
      return '<div class="ped ped-int"><div class="ped-lbl">Plain-English Intuition</div><div class="prose">' + renderRuns(b.runs, false) + "</div></div>";
    case "walkthrough":
      return '<div class="ped ped-walk"><div class="ped-lbl">Inline Worked Walkthrough</div>' +
        (b.title ? '<div class="ped-title">' + inlineTex(b.title) + "</div>" : "") +
        '<ol class="ped-steps">' +
        (b.steps || []).map((st, idx) => '<li><span class="sno-badge">' + (idx + 1) + '</span><div>' + renderRuns(st, false) + "</div></li>").join("") +
        "</ol></div>";
    case "pitfall":
      return '<div class="ped ped-pit"><div class="ped-lbl">Common Pitfall &amp; Sanity Check</div><div class="prose">' + renderRuns(b.runs, false) + "</div></div>";
    case "proof":
      return '<div class="proof">' +
        (b.title ? '<div class="ptitle">PROOF &middot; ' + inlineTex(b.title) + "</div>" : '<div class="ptitle">PROOF</div>') +
        '<div class="prose">' + renderRuns(b.runs, false) + "</div></div>";
    case "solution":
    case "verify":
    case "question":
      return '<div class="lbl">' + esc(b.label || (b.type === "verify" ? "Verification" : b.type === "question" ? "Question" : "Solution")) + '</div><div class="prose">' + renderRuns(b.runs, false) + "</div>";
    default:
      return "";
  }
}

function cardHTML(b) {
  const stmtRuns = b.statement && b.statement.length ? b.statement : (b.runs || []);
  const kids = (b.children || []).map(blockHTML).join("");
  return '<section class="card card-' + esc(b.type) + '">' +
    '<div class="card-head"><span class="kind">' + (KIND[b.type] || esc(b.type)) + '</span>' +
    (b.num ? '<span class="cnum">' + esc(b.num) + "</span>" : "") +
    '<h4 class="ctitle">' + inlineTex(b.title) + "</h4></div>" +
    '<div class="card-body">' +
    (stmtRuns.length ? '<div class="prose stmt">' + renderRuns(stmtRuns, false) + "</div>" : "") +
    kids +
    "</div></section>";
}

const s = T.meta.stats;
const solved = s.examples + s.problems;

// Build TOC
let tocHtml = '<section class="toc-page"><h1>Table of Contents</h1><div class="toc-cols">';
T.volumes.forEach(function (v) {
  tocHtml += '<div class="toc-vol">Volume ' + esc(v.roman) + " &mdash; " + esc(v.name) + "</div>";
  v.chapters.forEach(function (cn) {
    const ch = T.chapters.find(x => x.num === cn);
    if (!ch) return;
    const tp = titleParts(ch.title);
    tocHtml += '<div class="toc-ch"><a href="#ch' + ch.num + '"><span class="tc-n">Ch. ' + ch.num + '</span> ' + esc(tp.title) + '</a></div>';
    (ch.sections || []).forEach(function (sec) {
      tocHtml += '<div class="toc-sec">' + esc(sec.num) + " &middot; " + esc(sec.title) + "</div>";
    });
  });
});
tocHtml += '<div class="toc-vol">Appendices</div>';
tocHtml += '<div class="toc-ch"><a href="#app-formulas"><span class="tc-n">App. A</span> Master Formula Sheet (' + G.formulas.length + ' Identities)</a></div>';
tocHtml += '<div class="toc-ch"><a href="#app-glossary"><span class="tc-n">App. B</span> Encyclopedic Glossary (' + G.core.length + ' Concepts)</a></div>';
tocHtml += '</div></section>';

// Build Chapters grouped by Volume
let bodyHtml = "";
T.volumes.forEach(function (v) {
  bodyHtml += '<section class="vol-opener">' +
    '<div class="vol-kicker">VOLUME ' + esc(v.roman) + ' OF V</div>' +
    '<h1>' + esc(v.name) + '</h1>' +
    '<p class="vol-blurb">' + esc(v.blurb) + '</p>' +
    '<div class="vol-rule"></div>' +
    '</section>';

  v.chapters.forEach(function (cn) {
    const ch = T.chapters.find(x => x.num === cn);
    if (!ch) return;
    const tp = titleParts(ch.title);
    bodyHtml += '<article class="chapter" id="ch' + ch.num + '">' +
      '<header class="ch-head">' +
        '<div class="ch-kicker">VOLUME ' + esc(v.roman) + ' &middot; CHAPTER ' + ch.num + '</div>' +
        '<h2>' + esc(tp.title) + '</h2>' +
        (tp.deck ? '<p class="ch-deck">' + esc(tp.deck) + '</p>' : "") +
      '</header>';

    if (ch.introBox) {
      bodyHtml += '<div class="intro-box"><div class="ped-lbl">First-Principles Motivation</div>' +
        '<h3>' + esc(ch.introBox.title) + '</h3>' +
        '<div class="prose">' + renderRuns(ch.introBox.runs, false) + '</div></div>';
    }
    if (ch.symbolTable) {
      const st = ch.symbolTable;
      bodyHtml += '<table class="sym-table"><thead><tr>' +
        st.columns.map(c => '<th>' + esc(c) + '</th>').join("") +
        '</tr></thead><tbody>' +
        st.rows.map(row => '<tr>' + row.map(cell => '<td>' + renderRuns(cell, false) + '</td>').join("") + '</tr>').join("") +
        '</tbody></table>';
    }

    (ch.sections || []).forEach(function (sec) {
      const grouped = groupBlocks(sec.blocks || []);
      bodyHtml += '<section class="sec">' +
        '<h3 class="sec-title"><span class="sno">' + esc(sec.num) + '</span> ' + esc(sec.title) + '</h3>' +
        grouped.map(b => CARD[b.type] ? cardHTML(b) : blockHTML(b)).join("") +
        '</section>';
    });
    bodyHtml += '</article>';
  });
});

// Appendix A: Formula Sheet
const fCats = {};
G.formulas.forEach(f => { (fCats[f.cat] = fCats[f.cat] || []).push(f); });
let appA = '<section class="chapter" id="app-formulas"><header class="ch-head"><div class="ch-kicker">APPENDIX A</div><h2>Master Formula Sheet (' + G.formulas.length + ' Core Identities)</h2></header>';
Object.keys(fCats).forEach(cat => {
  appA += '<h3 class="sec-title">' + esc(cat) + '</h3><div class="fgrid">';
  fCats[cat].forEach(f => {
    appA += '<div class="fbox"><div class="ft">' + inlineTex(f.t) + ' <span class="fch">Ch. ' + f.ch + '</span></div>' + renderTex(f.l, true) + '</div>';
  });
  appA += '</div>';
});
appA += '</section>';

// Appendix B: Glossary
const gCats = {};
G.core.forEach(e => { (gCats[e.c] = gCats[e.c] || []).push(e); });
let appB = '<section class="chapter" id="app-glossary"><header class="ch-head"><div class="ch-kicker">APPENDIX B</div><h2>Encyclopedic Glossary (' + G.core.length + ' Concepts)</h2></header>';
Object.keys(gCats).forEach(cat => {
  appB += '<h3 class="sec-title">' + esc(cat) + '</h3><div class="ggrid">';
  gCats[cat].forEach(e => {
    appB += '<div class="gentry"><strong>' + inlineTex(e.t) + '</strong> <span class="fch">(Ch. ' + e.ch + ')</span><div class="gdef">' + inlineTex(e.d) + '</div></div>';
  });
  appB += '</div>';
});
appB += '</section>';

const coverHtml = `
<section class="cover">
  <div class="cover-frame">
    <div class="cover-kicker">THE COMPLETE SELF-CONTAINED EDITION &middot; VOLUMES I&ndash;V</div>
    <div class="cover-mark">&Sigma;</div>
    <h1 class="cover-title">MATHEMATICA</h1>
    <p class="cover-sub">From Absolute Arithmetic, Algebra &amp; Proof Literacy to Real &amp; Complex Analysis, Lie Groups, Transformers, Stochastic Calculus &amp; Quantitative Finance</p>
    <div class="cover-rule"></div>
    <div class="cover-stats">
      <div><b>5</b><span>Volumes</span></div>
      <div><b>${s.chapters}</b><span>Chapters (0&ndash;30)</span></div>
      <div><b>${s.sections}</b><span>Sections</span></div>
      <div><b>${s.theorems}</b><span>Formal Proofs</span></div>
      <div><b>${s.figures}</b><span>Visual Plates</span></div>
      <div><b>${solved}</b><span>Worked Solutions</span></div>
    </div>
    <p class="cover-note">Built from zero prerequisites with Plain-English Intuition, Concrete Numerical Walkthroughs, Common-Pitfall Warnings, Symbol Decoders, and Step-by-Step Derivations throughout.<br><br>Typeset natively in Newsreader, Inter, JetBrains Mono &amp; KaTeX &middot; https://pratyush-bit69.github.io/mathematica/</p>
  </div>
</section>`;

const fullHtml = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>MATHEMATICA — Complete Five-Volume Treatise</title>
<link rel="stylesheet" href="file://${ROOT}/assets/fonts/fonts.css">
<link rel="stylesheet" href="file://${ROOT}/assets/katex/katex.min.css">
<style>
  @page { size: A4; margin: 18mm 15mm 18mm 15mm; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; background: #fff; color: #14161c; font-family: 'Newsreader', Georgia, serif; font-size: 10pt; line-height: 1.56; }
  a { color: inherit; text-decoration: none; }
  .katex { font-size: 1.0em; color: #111; }
  .katex-display { margin: 4px 0; overflow-x: hidden; }

  /* Cover */
  .cover { page-break-after: always; height: 244mm; display: flex; align-items: stretch; overflow: hidden; }
  .cover-frame { flex: 1; border: 2px solid #14161c; padding: 18mm 16mm; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
  .cover-kicker { font-family: 'Inter', sans-serif; font-size: 8.5pt; font-weight: 700; letter-spacing: 0.2em; color: #b33224; margin-bottom: 10mm; }
  .cover-mark { width: 17mm; height: 17mm; background: #14161c; color: #f8f5ee; font-size: 26pt; display: flex; align-items: center; justify-content: center; margin-bottom: 6mm; border-radius: 3px; }
  .cover-title { font-size: 36pt; letter-spacing: 0.08em; font-weight: 500; margin: 0 0 5mm; }
  .cover-sub { font-size: 12.5pt; line-height: 1.48; color: #363c48; max-width: 140mm; margin: 0 0 9mm; font-style: italic; }
  .cover-rule { width: 45mm; height: 2px; background: #b33224; margin-bottom: 9mm; }
  .cover-stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6mm 12mm; width: 100%; max-width: 140mm; padding: 6mm 0; border-top: 1px solid #d4cfc3; border-bottom: 1px solid #d4cfc3; margin-bottom: 9mm; }
  .cover-stats b { display: block; font-size: 17pt; font-weight: 500; color: #14161c; }
  .cover-stats span { font-family: 'Inter', sans-serif; font-size: 7.5pt; letter-spacing: 0.12em; text-transform: uppercase; color: #5d6473; }
  .cover-note { font-family: 'Inter', sans-serif; font-size: 8.3pt; color: #5d6473; max-width: 135mm; line-height: 1.5; margin: 0; }

  /* TOC */
  .toc-page { page-break-after: always; }
  .toc-page h1 { font-size: 22pt; border-bottom: 2px solid #14161c; padding-bottom: 4mm; margin: 0 0 6mm; }
  .toc-cols { column-count: 2; column-gap: 9mm; }
  .toc-vol { font-family: 'Inter', sans-serif; font-size: 8.5pt; font-weight: 700; text-transform: uppercase; letter-spacing: 0.1em; color: #b33224; margin: 4.5mm 0 2mm; break-after: avoid; border-bottom: 1px solid #ded8cc; padding-bottom: 1mm; }
  .toc-ch { font-family: 'Inter', sans-serif; font-size: 8.5pt; font-weight: 600; margin: 2mm 0 0.6mm; break-after: avoid; color: #14161c; }
  .toc-ch .tc-n { font-family: 'JetBrains Mono', monospace; color: #1b4d7e; font-size: 7.8pt; }
  .toc-sec { font-family: 'Inter', sans-serif; font-size: 7.4pt; color: #525866; padding-left: 3.5mm; line-height: 1.35; }

  /* Volume opener */
  .vol-opener { page-break-before: always; padding-top: 42mm; text-align: center; page-break-after: always; }
  .vol-kicker { font-family: 'Inter', sans-serif; font-size: 9pt; font-weight: 700; letter-spacing: 0.2em; color: #b33224; margin-bottom: 5mm; }
  .vol-opener h1 { font-size: 26pt; font-weight: 500; margin: 0 auto 6mm; max-width: 145mm; line-height: 1.18; }
  .vol-blurb { font-size: 11.5pt; color: #4c525f; max-width: 135mm; margin: 0 auto 8mm; line-height: 1.6; }
  .vol-rule { width: 32mm; height: 2px; background: #14161c; margin: 0 auto; }

  /* Chapter */
  .chapter { page-break-before: always; }
  .ch-head { border-top: 2.5px solid #14161c; border-bottom: 1px solid #b5afa2; padding: 4mm 0 4.5mm; margin-bottom: 6mm; }
  .ch-kicker { font-family: 'Inter', sans-serif; font-size: 8pt; font-weight: 700; letter-spacing: 0.14em; color: #b33224; margin-bottom: 2mm; }
  .ch-head h2 { font-size: 20pt; font-weight: 500; margin: 0 0 1.5mm; line-height: 1.14; }
  .ch-deck { font-style: italic; color: #525866; margin: 0; font-size: 10pt; }

  .intro-box { border: 1px solid #d5cfc3; border-left: 3px solid #1b4d7e; background: #f8fafd; padding: 3.5mm 4.5mm; margin-bottom: 5mm; break-inside: avoid; }
  .intro-box h3 { font-size: 11pt; margin: 0 0 1.5mm; }
  .sym-table { width: 100%; border-collapse: collapse; margin: 0 0 6mm; font-size: 8.8pt; break-inside: avoid; }
  .sym-table th { font-family: 'Inter', sans-serif; font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.08em; text-align: left; background: #f3efe6; padding: 2.2mm 3mm; border-bottom: 1.5px solid #14161c; }
  .sym-table td { padding: 2.2mm 3mm; border-bottom: 1px solid #e4dfd4; vertical-align: top; }
  .sym-table td:first-child { font-weight: 600; width: 22%; }

  .sec-title { font-size: 13pt; font-weight: 600; margin: 6mm 0 3mm; padding-bottom: 1.5mm; border-bottom: 1px solid #d5cfc3; break-after: avoid; }
  .sno { font-family: 'JetBrains Mono', monospace; font-size: 10pt; color: #b33224; margin-right: 1.5mm; }
  .prose { margin-bottom: 2.5mm; }
  .bullet { display: flex; gap: 2.5mm; margin-bottom: 2mm; }
  .bullet .mk { color: #b33224; font-weight: 700; flex: none; }
  .display { margin: 3mm 0; padding: 2.8mm 4mm; background: #f7f4ec; border: 1px solid #e3ddd0; border-left: 2px solid #969ba8; text-align: center; break-inside: avoid; }
  .tier { margin: 5.5mm 0 3mm; padding: 2mm 3mm; background: #f3efe6; border-top: 1.5px solid #14161c; border-bottom: 1px solid #cfc9bc; font-family: 'Inter', sans-serif; font-size: 9pt; font-weight: 700; break-after: avoid; }
  .tier-mark { color: #b33224; font-family: 'Newsreader', serif; font-style: italic; }

  .ped { margin: 3.5mm 0 4.5mm; padding: 3.2mm 4.2mm; border: 1px solid #ddd7ca; border-left: 3px solid #1b4d7e; break-inside: avoid; }
  .ped-int { background: #f5f8fc; border-left-color: #1b4d7e; }
  .ped-walk { background: #fdfcf9; border-left-color: #1d6b59; }
  .ped-pit { background: #fdf9f0; border-left-color: #8f6315; }
  .ped-lbl { font-family: 'Inter', sans-serif; font-size: 7.5pt; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase; margin-bottom: 1.5mm; }
  .ped-int .ped-lbl { color: #1b4d7e; }
  .ped-walk .ped-lbl { color: #1d6b59; }
  .ped-pit .ped-lbl { color: #8f6315; }
  .ped-title { font-weight: 600; font-size: 10.2pt; margin-bottom: 2mm; }
  .ped-steps { list-style: none; margin: 0; padding: 0; }
  .ped-steps li { display: grid; grid-template-columns: 5.5mm 1fr; gap: 2.5mm; margin-bottom: 2mm; align-items: start; }
  .sno-badge { width: 5mm; height: 5mm; background: #e8f3ef; border: 1px solid #97c7ba; color: #1d6b59; font-family: 'JetBrains Mono', monospace; font-size: 7.8pt; font-weight: 700; display: flex; align-items: center; justify-content: center; margin-top: 0.6mm; }

  .fig-plate { margin: 4.5mm 0; border: 1px solid #c7c1b4; break-inside: avoid; }
  .fig-plate img { width: 100%; height: auto; display: block; padding: 2mm; background: #fff; }
  .fig-caption { padding: 2.2mm 3.5mm; background: #f4f1ea; border-top: 1px solid #ddd7ca; font-size: 8.8pt; color: #3d434f; }

  .card { margin: 3.5mm 0; border: 1px solid #d5cfc3; border-left: 3px solid #b33224; padding: 3mm 4mm; background: #fff; break-inside: avoid; }
  .card-example { border-left-color: #1b4d7e; }
  .card-problem { border-left-color: #8f6315; }
  .card-exam { border-left-color: #b33224; }
  .card-head { margin-bottom: 1.5mm; }
  .kind { font-family: 'Inter', sans-serif; font-size: 7.2pt; font-weight: 700; letter-spacing: 0.1em; color: #b33224; margin-right: 2mm; }
  .card-example .kind { color: #1b4d7e; }
  .card-problem .kind { color: #8f6315; }
  .cnum { font-family: 'JetBrains Mono', monospace; font-size: 8pt; color: #666; }
  .ctitle { font-size: 10.6pt; font-weight: 600; margin: 0.8mm 0 1.2mm; }
  .lbl { font-family: 'Inter', sans-serif; font-size: 7.3pt; font-weight: 700; text-transform: uppercase; letter-spacing: 0.1em; color: #1d6b59; margin: 2mm 0 0.8mm; }
  .proof { margin: 2mm 0 0; padding: 2.5mm 3.5mm; border-left: 2px solid #b33224; background: #fdf7f6; }
  .ptitle { font-family: 'Inter', sans-serif; font-size: 7.5pt; font-weight: 700; color: #b33224; margin-bottom: 1mm; }

  .fgrid, .ggrid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 3mm; margin-bottom: 5mm; }
  .fbox, .gentry { border: 1px solid #dcd6c9; padding: 2.5mm 3mm; break-inside: avoid; font-size: 9pt; }
  .ft { font-weight: 600; margin-bottom: 1mm; }
  .fch { font-family: 'JetBrains Mono', monospace; font-size: 7.5pt; color: #b33224; float: right; }
  .gdef { margin-top: 1mm; color: #343a46; font-size: 8.8pt; }
</style>
</head>
<body>
${coverHtml}
${tocHtml}
${bodyHtml}
${appA}
${appB}
</body>
</html>`;

fs.writeFileSync("/tmp/mathematica_book_print.html", fullHtml, "utf8");
console.log("Pre-rendered HTML:", Math.round(fullHtml.length / 1024), "KB");
"""


def main():
    with open(KA_TASK, "w", encoding="utf-8") as fh:
        fh.write(NODE_RENDERER)

    print("1/3 Pre-rendering all 9,000+ KaTeX spans via Node...")
    subprocess.run(["node", KA_TASK, ROOT], check=True)

    os.makedirs(OUT_DIR, exist_ok=True)
    print("2/3 Printing A4 PDF book via headless Chromium...")
    footer_tpl = (
        '<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#666;'
        'padding:0 15mm;display:flex;justify-content:space-between;border-top:0.5pt solid #ddd;padding-top:3pt;">'
        '<span>MATHEMATICA &middot; Complete Five-Volume Treatise (Ch. 0&ndash;30)</span>'
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
        '</div>'
    )
    header_tpl = (
        '<div style="width:100%;font-family:Inter,sans-serif;font-size:7pt;color:#777;'
        'padding:0 15mm;display:flex;justify-content:space-between;">'
        '<span>UNABRIDGED EDITION</span>'
        '<span>https://pratyush-bit69.github.io/mathematica/</span>'
        '</div>'
    )

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
        pg = b.new_page()
        pg.goto("file://" + HTML_PATH, wait_until="load", timeout=120000)
        pg.wait_for_timeout(1200)
        pg.pdf(
            path=OUT_PDF,
            format="A4",
            print_background=True,
            display_header_footer=True,
            header_template=header_tpl,
            footer_template=footer_tpl,
            margin={"top": "18mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
        )
        b.close()

    size_mb = os.path.getsize(OUT_PDF) / (1024 * 1024)
    print(f"3/3 Wrote {OUT_PDF} ({size_mb:.2f} MB)")
    subprocess.run(["pdfinfo", OUT_PDF], check=False)


if __name__ == "__main__":
    main()
