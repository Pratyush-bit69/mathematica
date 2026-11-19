/* =======================================================================
   MATHEMATICA — Stage 1-8 Video Curriculum controller
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));
  const C = window.CURRICULUM;
  if (!C) return;

  const DONE_KEY = "mathematica:curr_done";
  let done = {};
  try { done = JSON.parse(localStorage.getItem(DONE_KEY) || "{}"); } catch (e) { done = {}; }

  let stageFilter = "all";
  let query = "";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function saveDone() {
    try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (e) { /* ignore */ }
  }

  function renderProgress() {
    const host = $("#currProgress");
    if (!host) return;
    const total = C.meta.stats.subtopics;
    const n = Object.keys(done).filter(function (k) { return !!done[k]; }).length;
    const pct = total ? Math.round((n / total) * 100) : 0;
    host.innerHTML =
      '<div class="mono" style="font-size:12px"><b>' + n + " / " + total + "</b> subtopics completed (" + pct + "%)</div>" +
      '<div class="curr-progress-bar"><div class="curr-progress-fill" style="width:' + pct + '%"></div></div>' +
      '<span class="badge badge-blue">' + C.meta.stats.videos + " direct YouTube videos</span>" +
      '<span class="badge">7 Stages + Stage 8 Synthesis</span>';
  }

  function vidCard(v) {
    return '<a class="vid-link" href="' + esc(v.url) + '" target="_blank" rel="noopener noreferrer">' +
      '<span class="vid-title">' + esc(v.title) + " ↗</span>" +
      '<span class="vid-meta"><span>' + esc(v.channel || "YouTube Lecture") + "</span>" +
      (v.duration ? '<span class="vid-dur">' + esc(v.duration) + "</span>" : "") +
      "</span></a>";
  }

  function matchesSub(sub, st) {
    if (!query) return true;
    const hay = [
      sub.id, sub.title, sub.scope, st.title,
      (sub.lectures || []).map(function (v) { return v.title + " " + v.channel; }).join(" "),
      (sub.practice || []).map(function (v) { return v.title + " " + v.channel; }).join(" ")
    ].join(" ").toLowerCase();
    return hay.indexOf(query) >= 0;
  }

  function render() {
    const stagesHost = $("#currStages");
    const synthHost = $("#currSynthesis");

    if (stageFilter === "8") {
      stagesHost.innerHTML = "";
    } else {
      const stagesHtml = (C.stages || []).map(function (st) {
        if (stageFilter !== "all" && String(st.num) !== stageFilter) return "";
        const subs = (st.subtopics || []).filter(function (sub) { return matchesSub(sub, st); });
        if (!subs.length) return "";
        const vidCount = subs.reduce(function (a, s) {
          return a + (s.lectures || []).length + (s.practice || []).length;
        }, 0);
        return '<section class="stage-block" id="stage-' + st.num + '">' +
          '<header class="stage-head">' +
            '<div class="stage-head-top"><span class="stage-no">Stage ' + st.num + " of 7</span>" +
              '<span class="mono" style="color:var(--fg-faint)">' + subs.length + " subtopics · " + vidCount + " videos</span></div>" +
            "<h2>" + esc(st.title) + "</h2>" +
            (st.description ? '<p class="stage-desc">' + esc(st.description) + "</p>" : "") +
          "</header>" +
          '<div class="subtopic-table">' +
          subs.map(function (sub) {
            const isDone = !!done[sub.id];
            const chLinks = (sub.chapters || []).map(function (c) {
              return '<a href="reader.html#ch' + c + '" title="Open Chapter ' + c + ' in Treatise Reader">Ch. ' + c + "</a>";
            }).join("");
            return '<div class="sub-row' + (isDone ? " is-done" : "") + '" data-sub="' + esc(sub.id) + '">' +
              '<button type="button" class="sub-check" data-check="' + esc(sub.id) + '" aria-pressed="' + isDone + '" aria-label="Mark ' + esc(sub.id) + ' completed">' +
                '<svg viewBox="0 0 16 16" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8.5l3.2 3.2L13 4.8"/></svg>' +
              "</button>" +
              '<div>' +
                '<div class="sub-id">' + esc(sub.id) + "</div>" +
                '<div class="sub-title">' + esc(sub.title) + "</div>" +
                '<p class="sub-scope">' + esc(sub.scope) + "</p>" +
                (chLinks ? '<div class="sub-ch-links">' + chLinks + "</div>" : "") +
              "</div>" +
              '<div><div class="vid-col-label">Step 1 · Visual Intuition &amp; Lecture</div>' +
                '<div class="vid-list">' + (sub.lectures || []).map(vidCard).join("") + "</div></div>" +
              '<div><div class="vid-col-label">Step 2 · Worked Examples &amp; Practice</div>' +
                '<div class="vid-list">' + (sub.practice || []).map(vidCard).join("") + "</div></div>" +
              "</div>";
          }).join("") +
          "</div></section>";
      }).join("");
      stagesHost.innerHTML = stagesHtml || '<div class="modal-empty">No subtopic or video matches “' + esc(query) + '”.</div>';
    }

    const showSynth = (stageFilter === "all" || stageFilter === "8") && (!query || (C.synthesis || []).some(function (row) {
      return (row.pillar + " " + row.ai + " " + row.quant).toLowerCase().indexOf(query) >= 0;
    }));
    if (showSynth) {
      synthHost.innerHTML = '<section class="stage-block" id="synthesis">' +
        '<header class="stage-head">' +
          '<div class="stage-head-top"><span class="stage-no">Stage 8 · Capstone Synthesis</span>' +
            '<span class="mono" style="color:var(--fg-faint)">AI/ML ↔ Quantitative Finance</span></div>' +
          "<h2>Cross-Domain Synthesis — How Each Mathematical Pillar Powers Both Fields</h2>" +
          '<p class="stage-desc">Connect every abstract theorem you study to its dual implementation in Deep Learning and Stock Market Quantitative Finance.</p>' +
        "</header>" +
        '<div style="overflow-x:auto"><table class="synth-table"><thead><tr>' +
          "<th>Mathematical Pillar</th><th>AI &amp; Machine Learning Application</th><th>Stock Market &amp; Quantitative Finance Application</th>" +
        "</tr></thead><tbody>" +
        (C.synthesis || []).map(function (row) {
          const chs = (row.chapters || []).map(function (c) {
            return '<a href="reader.html#ch' + c + '">Ch. ' + c + "</a>";
          }).join("");
          return '<tr><td data-label="Mathematical Pillar">' + esc(row.pillar) + '<div class="sub-ch-links" style="margin-top:8px">' + chs + "</div></td>" +
            '<td data-label="AI &amp; Machine Learning Application">' + esc(row.ai) + '</td><td data-label="Quantitative Finance Application">' + esc(row.quant) + "</td></tr>";
        }).join("") +
        "</tbody></table></div></section>";
    } else {
      synthHost.innerHTML = "";
    }
  }

  function init() {
    renderProgress();
    render();

    $("#currStages").addEventListener("click", function (e) {
      const btn = e.target.closest("[data-check]");
      if (!btn) return;
      const id = btn.getAttribute("data-check");
      if (done[id]) delete done[id]; else done[id] = 1;
      saveDone();
      const row = btn.closest(".sub-row");
      if (row) row.classList.toggle("is-done", !!done[id]);
      btn.setAttribute("aria-pressed", done[id] ? "true" : "false");
      renderProgress();
    });

    $$("#stageFilters [data-stage]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        $$("#stageFilters .chip").forEach(function (b) { b.classList.remove("on"); });
        btn.classList.add("on");
        stageFilter = btn.getAttribute("data-stage");
        render();
      });
    });

    $("#cSearch").addEventListener("input", function (e) {
      query = e.target.value.trim().toLowerCase();
      render();
    });
    $("#cSearch").addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.target.value = ""; query = ""; render(); }
    });

    // Respect hash links like #stage-4 or #synthesis
    if (location.hash) {
      const target = document.getElementById(location.hash.slice(1));
      if (target) setTimeout(function () { target.scrollIntoView({ block: "start" }); }, 80);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
