/* =======================================================================
   EDUCATION SHOULD BE FREE — shared behaviour: theme, nav, search, lightbox, KaTeX util
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.prototype.slice.call((r || document).querySelectorAll(s));

  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* ------------------------------------------------------------ titles */
  function titleParts(raw) {
    const full = String(raw == null ? "" : raw).replace(/\s+/g, " ").trim();
    const m = full.match(/^(.*?):\s*(Complete Theory, Proofs & Applications)\.?$/i);
    if (m) return { title: m[1].trim(), deck: m[2] };
    return { title: full, deck: "" };
  }
  function shortTitle(raw) { return titleParts(raw).title; }

  /* ------------------------------------------------------------- LaTeX */
  const GLUE_WORDS = /^(a|an|and|are|as|at|be|by|cos|cot|csc|even|every|exp|for|from|gives|if|iff|in|is|lim|ln|log|max|min|not|odd|of|on|or|sec|sin|tan|the|then|to|where|with|arcsin|arccos|arctan|foci|vertices)$/i;

  function tidyTex(tex) {
    let out = String(tex || "")
      .replace(/\\in\//g, "\\notin ")
      .replace(/Ω/g, "\\Omega ")
      .replace(/\\bullet(?![a-zA-Z])/g, "\\bullet")
      .replace(/\\mathbb\{R\}_\{d\}/g, "\\mathbb{R}^{d}")
      .replace(/\\mathbb\{R\}_\{k\}/g, "\\mathbb{R}^{k}")
      .replace(/f\^\{1\}/g, "f^{-1}")
      .replace(/=,/g, "=")
      .replace(/,,/g, ",")
      .replace(/\\text\{d([a-zA-Z])\}/g, "\\mathrm{d}$1")
      .replace(/\\mathrm\{d\}(?![a-zA-Z\\{])/g, "\\mathrm{d}")
      .replace(/\\ well-defined/g, "\\text{ well-defined}");

    out = out.replace(/(\\text\{([^{}]*)\})(?=\\text\{([^{}]*)\})/g, function (m, whole, a, b) {
      if (/\s$/.test(a) || /^\s/.test(b)) return m;
      const prose = /[^\S]/.test(a) || /[^\S]/.test(b) ||
        GLUE_WORDS.test(a.trim()) || GLUE_WORDS.test(b.trim());
      return whole + (prose ? "\\ " : "");
    });
    out = out.replace(/\\text\{([^{}]*[A-Za-z0-9])\}\(/g, "\\text{$1 }(");
    out = out.replace(/\\text\{([^{}]*)\}\)([A-Za-z])/g, "\\text{$1})\\ $2");
    return out;
  }

  /* Render prose containing inline $...$ LaTeX into HTML with .mx spans */
  function inlineTexHTML(str) {
    const parts = String(str || "").split(/(\$[^$]+\$)/g);
    return parts.map(function (p) {
      if (p.length > 2 && p[0] === "$" && p[p.length - 1] === "$") {
        const tex = tidyTex(p.slice(1, -1));
        return '<span class="mx" data-tex="' + escapeHtml(tex) + '"></span>';
      }
      return escapeHtml(p);
    }).join("");
  }

  function renderMathIn(root) {
    if (!window.katex) return;
    $$("[data-tex]", root || document).forEach(function (el) {
      if (el.getAttribute("data-rendered") === "1") return;
      const display = el.classList.contains("block") || !!el.closest(".fmath");
      const tex = tidyTex(el.getAttribute("data-tex"));
      try {
        katex.render(tex, el, {
          throwOnError: false, displayMode: display, strict: false, trust: false
        });
        el.setAttribute("data-rendered", "1");
      } catch (e) {
        el.textContent = tex;
      }
    });
  }

  /* ------------------------------------------------------------ theme */
  const THEME_KEY = "mathematica:theme";
  const SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.4M12 19.6V22M4.2 4.2l1.7 1.7M18.1 18.1l1.7 1.7M2 12h2.4M19.6 12H22M4.2 19.8l1.7-1.7M18.1 5.9l1.7-1.7"/></svg>';
  const MOON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14.6A8.6 8.6 0 0 1 9.4 3.5a8.6 8.6 0 1 0 11.1 11.1z"/></svg>';

  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", t === "dark" ? "#07090f" : "#f6f7fa");
    $$("[data-theme-icon]").forEach(function (el) {
      el.innerHTML = t === "dark" ? SUN : MOON;
    });
    $$("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("title", t === "dark" ? "Switch to Swiss Observatory (light)" : "Switch to Deep Space Obsidian (dark)");
    });
  }

  function initTheme() {
    let t = null;
    try { t = localStorage.getItem(THEME_KEY); } catch (e) { /* ignore */ }
    if (t !== "light" && t !== "dark") {
      t = document.documentElement.getAttribute("data-theme") || "light";
    }
    applyTheme(t);
    document.addEventListener("click", function (e) {
      const btn = e.target.closest("[data-theme-toggle]");
      if (!btn) return;
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (err) { /* ignore */ }
      document.dispatchEvent(new CustomEvent("themechange", { detail: next }));
    });
  }

  /* -------------------------------------------------------------- nav */
  function initNav() {
    const nav = $(".nav");
    if (!nav) return;

    const here = (location.pathname.split("/").pop() || "index.html").toLowerCase();
    $$(".nav-links a").forEach(function (a) {
      const href = (a.getAttribute("href") || "").split("#")[0].toLowerCase();
      if (href && href === here) a.classList.add("active");
      else if (href === "reader.html" && here.indexOf("reader") === 0) a.classList.add("active");
      else if (href === "physics-reader.html" && here.indexOf("physics-reader") === 0) a.classList.add("active");
    });

    const links = $(".nav-links");
    const tools = $(".nav-tools");
    if (links && tools && !$(".nav-menu-btn")) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "icon-btn nav-menu-btn";
      btn.setAttribute("aria-label", "Open menu");
      btn.setAttribute("aria-expanded", "false");
      btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
      tools.appendChild(btn);

      const tray = document.createElement("div");
      tray.className = "nav-tray";
      tray.setAttribute("aria-hidden", "true");
      tray.innerHTML = '<div class="nav-tray-inner">' +
        '<div class="nav-tray-head"><span>Navigate</span><button class="icon-btn" type="button" data-nav-close aria-label="Close menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>' +
        '<nav class="nav-tray-links">' +
        Array.prototype.map.call(links.querySelectorAll("a"), function (a) {
          const href = a.getAttribute("href");
          const active = a.classList.contains("active") ? " active" : "";
          return '<a class="' + active.trim() + '" href="' + href + '">' + escapeHtml(a.textContent.trim()) + '<span aria-hidden="true">→</span></a>';
        }).join("") +
        '<a class="nav-tray-support" href="https://www.buymeachai.in/pratyush" target="_blank" rel="noopener noreferrer">Buy Pratyush a chai<span aria-hidden="true">↗</span></a>' +
        "</nav></div>";
      document.body.appendChild(tray);

      function setOpen(v) {
        document.body.classList.toggle("nav-open", v);
        btn.setAttribute("aria-expanded", v ? "true" : "false");
        btn.setAttribute("aria-label", v ? "Close menu" : "Open menu");
        tray.setAttribute("aria-hidden", v ? "false" : "true");
      }
      btn.addEventListener("click", function () {
        setOpen(!document.body.classList.contains("nav-open"));
      });
      tray.addEventListener("click", function (e) {
        if (e.target.closest("a") || e.target.closest("[data-nav-close]") || e.target === tray) setOpen(false);
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && document.body.classList.contains("nav-open")) setOpen(false);
      });
    }

    const onScroll = function () {
      nav.classList.toggle("scrolled", window.scrollY > 8);
      const top = $(".scroll-top");
      if (top) top.classList.toggle("show", window.scrollY > 650);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    const st = $(".scroll-top");
    if (st) {
      st.addEventListener("click", function () {
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    }
  }

  /* ---------------------------------------------------------- lightbox */
  let lightboxEl = null;
  function ensureLightbox() {
    if (lightboxEl) return lightboxEl;
    lightboxEl = document.createElement("div");
    lightboxEl.className = "lightbox";
    lightboxEl.setAttribute("role", "dialog");
    lightboxEl.setAttribute("aria-modal", "true");
    lightboxEl.innerHTML =
      '<div class="lightbox-box">' +
      '<div class="lightbox-top"><span id="lbTitle">Plate</span>' +
      '<button class="icon-btn" type="button" data-lb-close aria-label="Close plate">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>' +
      '<div class="lightbox-img-wrap"><img id="lbImg" alt=""></div>' +
      '<div class="lightbox-cap" id="lbCap"></div></div>';
    document.body.appendChild(lightboxEl);
    lightboxEl.addEventListener("click", function (e) {
      if (e.target === lightboxEl || e.target.closest("[data-lb-close]")) closeLightbox();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && lightboxEl.classList.contains("open")) closeLightbox();
    });
    return lightboxEl;
  }

  function openLightbox(src, captionHtml, title) {
    const lb = ensureLightbox();
    $("#lbTitle", lb).textContent = title || "Treatise Visual Plate";
    const img = $("#lbImg", lb);
    img.src = src;
    img.alt = title || "Scientific figure";
    const cap = $("#lbCap", lb);
    cap.innerHTML = captionHtml || "";
    renderMathIn(cap);
    lb.classList.add("open");
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    if (!lightboxEl) return;
    lightboxEl.classList.remove("open");
    document.body.style.overflow = "";
  }

  /* ----------------------------------------------------------- search */
  const CARD_TYPES = { theorem: 1, example: 1, problem: 1, exam: 1, law: 1 };
  const CARD_LABEL = {
    theorem: "Theorem", example: "Worked example", problem: "Problem", exam: "Final Exam", law: "Fundamental Law"
  };

  function runsText(runs) {
    let txt = "";
    (runs || []).forEach(function (r) {
      if (r.k === "text") txt += r.v;
      else if (r.k === "math" && r.latex) txt += " " + Index.plain(r.latex) + " ";
    });
    return txt.replace(/\s+/g, " ").trim();
  }

  const Index = {
    entries: [],
    ready: false,
    build: function () {
      if (this.ready) return;
      const self = this;

      function push(entry) {
        if (!entry.body || entry.body.length < 2) return;
        self.entries.push(entry);
      }

      /* 1. Mathematics Treatise (if loaded) */
      const T = window.TREATISE;
      if (T) {
        T.chapters.forEach(function (ch) {
          const chapterTitle = titleParts(ch.title).title;
          const chapterCtx = "Ch. " + ch.num;

          const introParts = [];
          if (ch.introBox) introParts.push(ch.introBox.title + " " + runsText(ch.introBox.runs));
          if (ch.symbolTable) {
            (ch.symbolTable.rows || []).forEach(function (row) {
              row.forEach(function (cell) { introParts.push(runsText(cell)); });
            });
          }
          if (!introParts.length) {
            (ch.intro || []).forEach(function (b) { introParts.push(runsText(b.runs)); });
          }
          const intro = introParts.filter(Boolean).join(" ");
          if (intro) {
            push({
              subj: "Math",
              title: chapterTitle,
              kicker: "Chapter opener",
              ctx: chapterCtx,
              body: intro,
              href: "reader.html#ch" + ch.num
            });
          }

          (ch.sections || []).forEach(function (sec) {
            const secHref = "reader.html#ch" + ch.num + "-" + sec.num.replace(/\./g, "-");
            const blocks = sec.blocks || [];
            const prose = [];

            for (let i = 0; i < blocks.length; i++) {
              const b = blocks[i];
              if (CARD_TYPES[b.type]) {
                const parts = [runsText(b.statement || b.runs)];
                let j = i + 1;
                while (j < blocks.length && !CARD_TYPES[blocks[j].type] && blocks[j].type !== "figure") {
                  if (blocks[j].type !== "tier") parts.push(runsText(blocks[j].runs));
                  j++;
                }
                const kind = CARD_LABEL[b.type];
                const label = kind + (b.num ? " " + b.num : "");
                const slug = String(b.num || "0").replace(/\./g, "-");
                push({
                  subj: "Math",
                  title: b.title || label,
                  kicker: label,
                  ctx: chapterCtx + " · §" + sec.num,
                  body: parts.filter(Boolean).join(" "),
                  href: "reader.html#t-ch" + ch.num + "-" + b.type + "-" + slug
                });
                i = j - 1;
              } else if (b.type === "figure") {
                push({
                  subj: "Math",
                  title: "Figure " + b.num,
                  kicker: "Visual Plate",
                  ctx: chapterCtx + " · §" + sec.num,
                  body: runsText(b.caption),
                  href: secHref
                });
              } else if (b.type === "walkthrough") {
                if (b.title) prose.push(b.title);
                (b.steps || []).forEach(function (st) {
                  const t = runsText(st);
                  if (t) prose.push(t);
                });
              } else if (b.type !== "tier") {
                const t = runsText(b.runs);
                if (t) prose.push(t);
              }
            }

            if (prose.length) {
              push({
                subj: "Math",
                title: sec.title,
                kicker: "Section " + sec.num,
                ctx: chapterCtx + " · §" + sec.num,
                body: prose.join(" "),
                href: secHref
              });
            }
          });
        });
      }

      if (window.CURRICULUM) {
        (window.CURRICULUM.stages || []).forEach(function (st) {
          (st.subtopics || []).forEach(function (sub) {
            const vids = (sub.lectures || []).concat(sub.practice || []).map(function (v) {
              return v.title + " " + v.channel;
            }).join(" ");
            push({
              subj: "Math",
              title: sub.title,
              kicker: "Video " + sub.id,
              ctx: "Stage " + st.num,
              body: sub.scope + " " + vids,
              href: "curriculum.html#stage-" + st.num
            });
          });
        });
      }

      /* 2. Physics Treatise & Glossary (if loaded) */
      const PT = window.PHYSICS_TREATISE;
      if (PT) {
        PT.chapters.forEach(function (ch) {
          const chId = ch.num;
          const chCtx = typeof chId === "number" ? "Ch. " + chId : "Appendix " + chId;
          const introParts = [];
          if (ch.intuitionBox) introParts.push(runsText(ch.intuitionBox.runs));
          (ch.intro || []).forEach(function (b) {
            if (b.type === "example") {
              push({
                subj: "Physics",
                title: b.title || ("Worked Example " + b.num),
                kicker: "Example " + b.num,
                ctx: chCtx,
                body: runsText(b.statement) + " " + (b.children || []).map((c) => runsText(c.runs)).join(" "),
                href: "physics-reader.html#ch" + chId
              });
            } else {
              introParts.push(runsText(b.runs));
            }
          });
          if (introParts.filter(Boolean).length) {
            push({
              subj: "Physics",
              title: ch.title,
              kicker: chCtx,
              ctx: ch.level || "Physics",
              body: introParts.filter(Boolean).join(" "),
              href: "physics-reader.html#ch" + chId
            });
          }

          (ch.sections || []).forEach(function (sec) {
            const secHref = "physics-reader.html#ch" + chId + "-" + String(sec.num).replace(/\./g, "-");
            const prose = [];
            (sec.blocks || []).forEach(function (b) {
              if (b.type === "example" || b.type === "problem") {
                const label = (b.type === "example" ? "Example " : "Problem ") + (b.num || "");
                const slug = String(b.num || "0").replace(/\./g, "-");
                const childText = (b.children || []).map(function (c) { return runsText(c.runs); }).join(" ");
                push({
                  subj: "Physics",
                  title: b.title || label,
                  kicker: label,
                  ctx: chCtx + " · §" + sec.num,
                  body: runsText(b.statement || b.runs) + " " + childText,
                  href: "physics-reader.html#p-ch" + chId + "-" + b.type + "-" + slug
                });
              } else if (b.type === "law") {
                push({
                  subj: "Physics",
                  title: b.title || "Fundamental Law",
                  kicker: "Fundamental Law",
                  ctx: chCtx + " · §" + sec.num,
                  body: runsText(b.runs),
                  href: secHref
                });
              } else if (b.type === "figure") {
                push({
                  subj: "Physics",
                  title: "Figure " + b.num,
                  kicker: "Scientific Plate",
                  ctx: chCtx + " · §" + sec.num,
                  body: runsText(b.caption),
                  href: secHref
                });
              } else {
                const t = runsText(b.runs);
                if (t) prose.push(t);
              }
            });
            if (prose.length) {
              push({
                subj: "Physics",
                title: sec.title,
                kicker: "Section " + sec.num,
                ctx: chCtx,
                body: prose.join(" "),
                href: secHref
              });
            }
          });
        });
      }

      const PG = window.PHYSICS_GLOSSARY;
      if (PG && PG.concepts) {
        PG.concepts.forEach(function (c) {
          push({
            subj: "Physics",
            title: c.t,
            kicker: "Glossary Concept",
            ctx: "Ch. " + c.ch,
            body: runsText(c.runs),
            href: "physics-glossary.html"
          });
        });
      }

      /* 3. Lightweight Portal Cross-Subject Index (on index.html) */
      if (window.PORTAL_INDEX && !T && !PT) {
        (window.PORTAL_INDEX.entries || []).forEach(function (e) {
          push(e);
        });
      }

      this.ready = true;
    },
    query: function (q) {
      this.build();
      const s = q.trim().toLowerCase();
      if (s.length < 2) return [];
      const terms = s.split(/\s+/);
      const out = [];
      for (let i = 0; i < this.entries.length; i++) {
        const e = this.entries[i];
        const title = (e.kicker + " " + e.title + " " + (e.subj || "")).toLowerCase();
        const hay = title + " " + e.body.toLowerCase();
        let score = 0;
        let ok = true;
        for (let t = 0; t < terms.length; t++) {
          const p = hay.indexOf(terms[t]);
          if (p < 0) { ok = false; break; }
          score += 1;
          if (title.indexOf(terms[t]) >= 0) score += 7;
        }
        if (!ok) continue;
        out.push({ e: e, score: score, pos: hay.indexOf(terms[0]) });
      }
      out.sort(function (a, b) { return b.score - a.score; });
      const total = out.length;
      const items = out.slice(0, 40);
      items.total = total;
      return items;
    }
  };

  Index.plain = function (tex) {
    return String(tex)
      .replace(/\\[a-zA-Z]+/g, " ")
      .replace(/\\([{}(),;:!])/g, " $1 ")
      .replace(/[{}_^]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  };

  function highlight(text, q) {
    const terms = q.trim().split(/\s+/).filter(Boolean);
    let html = escapeHtml(text);
    terms.forEach(function (t) {
      const esc = t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      html = html.replace(new RegExp("(" + esc + ")", "gi"), "<mark>$1</mark>");
    });
    return html;
  }

  function initSearch() {
    const modal = $("#searchModal");
    if (!modal) return;
    const input = $("#searchInput");
    const results = $("#searchResults");
    let sel = 0;
    let current = [];

    function emptyHint() {
      if (window.PORTAL_INDEX && !window.TREATISE && !window.PHYSICS_TREATISE) {
        return "Type at least two characters to search across Mathematics (36 chapters), Physics (63 chapters), and 16 interactive labs.";
      }
      if (window.PHYSICS_TREATISE) {
        return "Type at least two characters to search across 63 Physics chapters, 32 scientific plates, Fundamental Laws, worked examples & glossary.";
      }
      return "Type at least two characters to search across all 36 chapters, 855 worked solutions, 44 formal proofs, and 17 visual plates.";
    }

    function open() {
      modal.classList.add("open");
      document.body.style.overflow = "hidden";
      render(input.value);
      setTimeout(function () { input.focus(); input.select(); }, 30);
    }
    function close() {
      modal.classList.remove("open");
      document.body.style.overflow = "";
    }
    document.addEventListener("click", function (e) {
      if (e.target.closest("[data-search-open]")) { e.preventDefault(); open(); }
      if (e.target.closest("[data-search-close]")) { e.preventDefault(); close(); }
    });
    modal.addEventListener("click", function (e) { if (e.target === modal) close(); });

    function snippet(text, q, max) {
      const clean = String(text || "");
      const terms = q.trim().toLowerCase().split(/\s+/).filter(Boolean);
      let p = -1;
      for (let i = 0; i < terms.length && p < 0; i++) p = clean.toLowerCase().indexOf(terms[i]);
      if (p <= 40) return clean.length > max ? clean.slice(0, max) + "…" : clean;
      const start = Math.max(0, p - 45);
      const end = Math.min(clean.length, start + max);
      return (start > 0 ? "…" : "") + clean.slice(start, end) + (end < clean.length ? "…" : "");
    }

    function setFoot(n, q) {
      const foot = $("#searchFoot");
      if (!foot) return;
      if (!q || q.trim().length < 2) foot.textContent = "Searches chapters, theorems, plates & labs";
      else if (!n) foot.textContent = "No results";
      else if (n > 40) foot.textContent = "40 of " + n + " results";
      else foot.textContent = n + " result" + (n === 1 ? "" : "s");
    }

    function render(q) {
      if (!q || q.trim().length < 2) {
        results.innerHTML = '<div class="modal-empty">' + emptyHint() + "</div>";
        current = []; sel = 0;
        setFoot(0, q);
        return;
      }
      current = Index.query(q);
      if (!current.length) {
        results.innerHTML = '<div class="modal-empty">No matches for “' + escapeHtml(q) + '”.</div>';
        setFoot(0, q);
        return;
      }
      results.innerHTML = current.map(function (r, i) {
        const body = snippet(r.e.body, q, 185);
        const subjCls = r.e.subj ? (" is-" + String(r.e.subj).toLowerCase()) : "";
        const subjTag = r.e.subj ? '<span class="sr-subj' + subjCls + '">' + escapeHtml(r.e.subj) + "</span>" : "";
        return '<a class="sr' + (i === sel ? " sel" : "") + '" href="' + r.e.href + '">' +
          '<div class="t">' + subjTag + '<span class="sr-kind">' + highlight(r.e.kicker, q) + '</span>' +
          '<span class="sr-title">' + highlight(r.e.title, q) + "</span></div>" +
          '<div class="c"><span class="badge badge-gold">' + escapeHtml(r.e.ctx) + "</span>" +
          '<span class="snippet">' + highlight(body, q) + "</span></div></a>";
      }).join("");
      setFoot(current.total == null ? current.length : current.total, q);
    }

    input.addEventListener("input", function () { sel = 0; render(input.value); });

    function move(d) {
      if (!current.length) return;
      sel = (sel + d + current.length) % current.length;
      const items = $$(".sr", results);
      items.forEach(function (el, i) { el.classList.toggle("sel", i === sel); });
      if (items[sel]) items[sel].scrollIntoView({ block: "nearest" });
    }

    document.addEventListener("keydown", function (e) {
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
        e.preventDefault(); open(); return;
      }
      if ((e.key === "/" || e.key === "'") && !/^(INPUT|TEXTAREA|SELECT)$/.test(
        document.activeElement.tagName) && !document.activeElement.isContentEditable) {
        e.preventDefault(); open(); return;
      }
      if (e.key === "Escape" && modal.classList.contains("open")) { close(); return; }
      if (!modal.classList.contains("open")) return;
      if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        const item = $$(".sr", results)[sel];
        if (item) { location.href = item.getAttribute("href"); close(); }
      }
    });
  }

  /* ------------------------------------------ crisp vector UI arrows */
  const ARROW_SVG = {
    "→": '<svg class="ui-arrow %CLS%" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 8h10.5M9 4l4 4-4 4"/></svg>',
    "←": '<svg class="ui-arrow %CLS%" viewBox="0 0 16 16" aria-hidden="true"><path d="M13.5 8H3M7 4L3 8l4 4"/></svg>',
    "↗": '<svg class="ui-arrow %CLS%" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 11.5L11.5 4.5M6 4.5h5.5V10"/></svg>'
  };

  function upgradeArrows(root) {
    if (!root || !document.createTreeWalker) return;
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    const hits = [];
    let n;
    while ((n = walker.nextNode())) {
      if (!n.nodeValue || !/[→←↗]/.test(n.nodeValue)) continue;
      const p = n.parentElement;
      if (!p || p.closest(".katex, .katex-display, script, style, textarea, input, code, pre, svg")) continue;
      hits.push(n);
    }
    hits.forEach(function (node) {
      const val = node.nodeValue;
      const parts = val.split(/(\s*[→←↗]\s*)/g);
      if (parts.length <= 1) return;
      const frag = document.createDocumentFragment();
      parts.forEach(function (part) {
        if (!part) return;
        const m = part.match(/^(\s*)([→←↗])(\s*)$/);
        if (m) {
          const ch = m[2];
          const solo = val.trim() === ch;
          let cls = "ui-arrow-solo";
          if (!solo) {
            if (m[1] && m[3]) cls = "ui-arrow-mid";
            else if (ch === "←" || m[3]) cls = "ui-arrow-l";
            else cls = "ui-arrow-r";
          }
          const wrap = document.createElement("span");
          wrap.innerHTML = ARROW_SVG[ch].replace("%CLS%", cls);
          if (wrap.firstChild) frag.appendChild(wrap.firstChild);
        } else {
          frag.appendChild(document.createTextNode(part));
        }
      });
      if (node.parentNode) node.parentNode.replaceChild(frag, node);
    });
  }

  function initArrows() {
    upgradeArrows(document.body);
    if (!window.MutationObserver) return;
    let queued = false;
    const mo = new MutationObserver(function (muts) {
      if (queued) return;
      for (let i = 0; i < muts.length; i++) {
        const t = muts[i].target;
        if (t && t.nodeType === 1 && t.closest && t.closest(".katex, .katex-display")) continue;
        queued = true;
        requestAnimationFrame(function () {
          queued = false;
          upgradeArrows(document.body);
        });
        break;
      }
    });
    mo.observe(document.body, { childList: true, subtree: true, characterData: true });
  }

  function init() {
    initTheme();
    initNav();
    initSearch();
    initArrows();
    document.documentElement.classList.add("ready");
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();

  const api = {
    Index: Index,
    escapeHtml: escapeHtml,
    highlight: highlight,
    titleParts: titleParts,
    shortTitle: shortTitle,
    tidyTex: tidyTex,
    inlineTexHTML: inlineTexHTML,
    renderMathIn: renderMathIn,
    openLightbox: openLightbox,
    closeLightbox: closeLightbox
  };
  window.Mathematica = api;
  window.ESBF = api;
})();
