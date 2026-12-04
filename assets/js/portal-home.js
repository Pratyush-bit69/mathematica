/* =======================================================================
   EDUCATION SHOULD BE FREE — Portal Home Controller
   Renders KaTeX equations, featured cross-discipline visual plates, and lightbox.
   ======================================================================= */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const M = window.Mathematica || window.ESBF || {};

  const FEATURED_PLATES = [
    {
      subj: "Mathematics",
      num: "Math Plate II",
      title: "Matrix Calculus & Spectral Geometry",
      src: "assets/img/figures/fig-02-ch11.png",
      href: "reader.html#ch11",
      cap: "Multivariable gradients, Hessians & spectral quadratic forms from Volume IV."
    },
    {
      subj: "Physics",
      num: "Physics Fig. 24.1",
      title: "Kerr Rotating Black Hole & Ergosphere",
      src: "assets/img/physics/fig-24-ch24.png",
      href: "physics-reader.html#ch24",
      cap: "Poloidal ergosphere, horizons $r_\\pm$, and prograde/retrograde ISCO radii."
    },
    {
      subj: "Mathematics",
      num: "Math Plate XV",
      title: "Lie Groups & Geometric Flows",
      src: "assets/img/figures/fig-15-ch28.png",
      href: "reader.html#ch28",
      cap: "Multivariable geometry, vector calculus & rotational manifolds."
    },
    {
      subj: "Physics",
      num: "Physics Fig. 18.1",
      title: "Quantum Harmonic Oscillator & Tunneling",
      src: "assets/img/physics/fig-18-ch18.png",
      href: "physics-reader.html#ch18",
      cap: "Eigenstates $\\psi_n(\\xi)$ and exact barrier transmission $T(E/V_0)$."
    },
    {
      subj: "Mathematics",
      num: "Math Plate XVII",
      title: "Logistic Bifurcation & Chaos",
      src: "assets/img/figures/fig-17-ch35.png",
      href: "reader.html#ch35",
      cap: "Period-doubling cascade into deterministic chaos from Volume V."
    },
    {
      subj: "Physics",
      num: "Physics Fig. 31.1",
      title: "QED Diagrams & QCD Running Coupling",
      src: "assets/img/physics/fig-31-ch31.png",
      href: "physics-reader.html#ch31",
      cap: "Asymptotic freedom $\\alpha_s(Q)$ vs. QED vacuum polarization screening."
    },
    {
      subj: "Mathematics",
      num: "Math Plate XIII",
      title: "Fiedler Spectral Graph Cuts",
      src: "assets/img/figures/fig-13-ch25.png",
      href: "reader.html#ch25",
      cap: "Algebraic connectivity $\\lambda_2(L)$ and spectral clustering."
    },
    {
      subj: "Physics",
      num: "Physics Fig. 17.1",
      title: "Minkowski Spacetime & Light Cones",
      src: "assets/img/physics/fig-17-ch17.png",
      href: "physics-reader.html#ch17",
      cap: "Invariant hyperbolas, boosted axes $(x', ct')$, and relativistic kinetic energy."
    }
  ];

  function renderGallery() {
    const host = $("#portalPlatesGrid");
    if (!host) return;
    host.innerHTML = FEATURED_PLATES.map(function (p, idx) {
      const capHtml = M.inlineTexHTML ? M.inlineTexHTML(p.cap) : p.cap;
      return '<article class="plate-card">' +
        '<div class="plate-card-img" role="button" tabindex="0" data-portal-zoom="' + idx + '" aria-label="Zoom ' + p.title + '">' +
          '<img src="' + p.src + '" alt="' + p.title + '">' +
        '</div>' +
        '<div class="plate-card-body">' +
          '<div class="plate-card-meta"><span>' + p.num + '</span>' +
          '<a href="' + p.href + '">' + p.subj + ' →</a></div>' +
          '<p class="plate-card-cap"><strong>' + p.title + '</strong> — ' + capHtml + '</p>' +
        '</div></article>';
    }).join("");

    host.addEventListener("click", function (e) {
      const btn = e.target.closest("[data-portal-zoom]");
      if (!btn) return;
      const p = FEATURED_PLATES[+btn.getAttribute("data-portal-zoom")];
      if (!p || !M.openLightbox) return;
      const capHtml = M.inlineTexHTML ? M.inlineTexHTML(p.cap) : p.cap;
      M.openLightbox(p.src, "<strong>" + p.title + "</strong> — " + capHtml, p.num + " · " + p.subj);
    });
  }

  function upgradeInlineLabTex() {
    if (!M.inlineTexHTML) return;
    document.querySelectorAll(".portal-lab-card p").forEach(function (p) {
      if (p.textContent && p.textContent.indexOf("$") !== -1) {
        p.innerHTML = M.inlineTexHTML(p.textContent);
      }
    });
  }

  function init() {
    renderGallery();
    upgradeInlineLabTex();
    if (M.renderMathIn) M.renderMathIn(document.body);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
