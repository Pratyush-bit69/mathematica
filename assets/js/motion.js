/* ==========================================================================
   VANGUARD — Micro-Interactions & Pointer Spotlight Engine
   Zero dependencies, 60fps GPU-accelerated, respects prefers-reduced-motion.
   ========================================================================== */
(function () {
  "use strict";

  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function initCardSpotlights() {
    if (reduced) return;
    const selector = ".subject-card, .portal-lab-card, .upcoming-card, #volumeGrid .vol, .part-card, .companion-card";
    document.addEventListener("pointermove", function (e) {
      const card = e.target && e.target.closest ? e.target.closest(selector) : null;
      if (!card) return;
      const r = card.getBoundingClientRect();
      card.style.setProperty("--mx", (e.clientX - r.left).toFixed(1) + "px");
      card.style.setProperty("--my", (e.clientY - r.top).toFixed(1) + "px");
    }, { passive: true });
  }

  function initReveals() {
    if (reduced || !window.IntersectionObserver) return;
    const targets = document.querySelectorAll(
      ".section-head, .subject-card, .portal-lab-card, .upcoming-card, .plate-card, .support-inner"
    );
    const vh = window.innerHeight || 900;
    const obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("vg-in");
          obs.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -4% 0px", threshold: 0.04 });

    targets.forEach(function (el) {
      const rect = el.getBoundingClientRect();
      // Keep above-the-fold content immediately crisp without flicker
      if (rect.top > vh * 0.92) {
        el.classList.add("vg-reveal");
        obs.observe(el);
      }
    });
  }

  function init() {
    initCardSpotlights();
    initReveals();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
