/* Validate every LaTeX span in physics-treatise.js and physics-glossary.js with KaTeX. */
const fs = require("fs");
const path = require("path");
const katex = require(path.join(__dirname, "..", "assets", "katex", "katex.min.js"));

global.window = {};
eval(fs.readFileSync(path.join(__dirname, "..", "assets", "data", "physics-treatise.js"), "utf8")
  .replace(/^window\.PHYSICS_TREATISE\s*=/, "globalThis.PHYSICS_TREATISE ="));
eval(fs.readFileSync(path.join(__dirname, "..", "assets", "data", "physics-glossary.js"), "utf8")
  .replace(/^window\.PHYSICS_GLOSSARY\s*=/, "globalThis.PHYSICS_GLOSSARY ="));

const PT = globalThis.PHYSICS_TREATISE;
const PG = globalThis.PHYSICS_GLOSSARY;

let total = 0, ok = 0;
const failures = {};
const samples = [];

function check(tex, where) {
  total++;
  try {
    katex.renderToString(tex, { throwOnError: true, strict: false });
    ok++;
  } catch (e) {
    const key = String(e.message).slice(0, 90);
    failures[key] = (failures[key] || 0) + 1;
    if (samples.length < 30) samples.push({ tex: tex.slice(0, 160), msg: key, where });
  }
}

function runs(list, where) {
  (list || []).forEach(function (r) {
    if (r && r.k === "math" && r.latex) check(r.latex, where);
  });
}

function inlineStr(str, where) {
  String(str || "").split(/(\$[^$]+\$)/g).forEach(function (p) {
    if (p.length > 2 && p[0] === "$" && p[p.length - 1] === "$") {
      check(p.slice(1, -1), where);
    }
  });
}

PT.chapters.forEach(function (ch) {
  if (ch.intuitionBox) runs(ch.intuitionBox.runs, "ch" + ch.num + " [intuition]");
  (ch.intro || []).forEach((b) => runs(b.runs, "ch" + ch.num + " [intro]"));
  (ch.sections || []).forEach(function (s) {
    (s.blocks || []).forEach(function (b) {
      runs(b.runs, "ch" + ch.num + " §" + s.num);
      runs(b.statement, "ch" + ch.num + " §" + s.num + " [statement]");
      if (b.caption) runs(b.caption, "ch" + ch.num + " §" + s.num + " [caption]");
      if (b.headers) b.headers.forEach((h) => runs(h, "ch" + ch.num + " [tbl header]"));
      if (b.rows) b.rows.forEach((row) => row.forEach((cell) => runs(cell, "ch" + ch.num + " [tbl cell]")));
      if (b.children) b.children.forEach((c) => runs(c.runs, "ch" + ch.num + " §" + s.num + " [child]"));
    });
  });
});

(PG.concepts || []).forEach((c) => runs(c.runs, "glossary concept: " + c.t));
(PG.formulas || []).forEach((f) => check(f.l, "glossary formula: " + f.t));
(PG.identities || []).forEach((id) => check(id.l, "identity: " + id.t));
(PG.curvilinear || []).forEach((cv) => {
  check(cv.grad, "curv grad");
  check(cv.div, "curv div");
  check(cv.lap, "curv lap");
});
(PG.experiments || []).forEach((ex) => {
  inlineStr(ex.name, "exp name");
  inlineStr(ex.measurement, "exp meas");
  inlineStr(ex.impact, "exp impact");
});

console.log("total math spans:", total);
console.log("parsed cleanly  :", ok, "(" + ((ok / total) * 100).toFixed(2) + "%)");
if (Object.keys(failures).length) {
  console.log("\n--- failure modes ---");
  Object.entries(failures).sort((a, b) => b[1] - a[1]).slice(0, 20).forEach((e) => {
    console.log(String(e[1]).padStart(6), e[0]);
  });
  console.log("\n--- samples ---");
  samples.slice(0, 20).forEach((s) => {
    console.log("[" + s.where + "] " + s.tex);
    console.log("    -> " + s.msg);
  });
}
if (ok / total < 0.995) {
  process.exit(1);
}
