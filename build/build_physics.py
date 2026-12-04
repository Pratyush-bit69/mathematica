#!/usr/bin/env python3
"""Build assets/data/physics-treatise.js, physics-glossary.js & portal-index.js."""
import html as _html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

import pdfxml
import extract
import docbuild
import mathast as MA

# Configure extract/mathast/docbuild for the Physics Compendium PDF (648x972 XML)
extract.SCRIPT_MAX = 14.2
extract.PAGE_CENTER = 324.0
extract.TEXT_LEFT = 84.0
extract.TEXT_RIGHT = 564.0
extract.MATH_FAMS.update({"CMMIB10", "EUFM10"})
docbuild.PAGE_CENTER = 324.0
docbuild.TEXT_LEFT = 84.0
docbuild.TEXT_RIGHT = 564.0

_orig_classify = extract.classify


def _physics_classify(word, item):
    # Bold URWPalladioL at size >= 14 is small-caps heading text (INTUITION FIRST, FUNDAMENTAL LAW, etc.)
    if item.family == "URWPalladioL" and item.bold and item.size >= 14.0:
        return "text"
    return _orig_classify(word, item)


extract.classify = _physics_classify
docbuild.classify = _physics_classify

MA.LATEX.update({
    "≲": r"\lesssim",
    "≳": r"\gtrsim",
    "□": r"\Box",
    "Ξ": r"\Xi",
    "Ψ": r"\Psi",
    "∝": r"\propto",
    "Ω": r"\Omega",
    "↑": r"\uparrow",
    "↓": r"\downarrow",
    "≫": r"\gg",
    "⊕": r"\oplus",
    "⋆": r"\star",
    "ℓ": r"\ell",
})
MA.SKIP_CHARS.update(set(""))

PDF = os.path.join(ROOT, "assets", "pdf", "TheCompleteCompendiumofPhysicsZerotoHero.pdf")
WORK = "/tmp/physpdf"
XML = os.path.join(WORK, "doc.xml")
P1 = os.path.join(WORK, "p1.html")
OUT_TREATISE = os.path.join(ROOT, "assets", "data", "physics-treatise.js")
OUT_GLOSSARY = os.path.join(ROOT, "assets", "data", "physics-glossary.js")
OUT_PORTAL = os.path.join(ROOT, "assets", "data", "portal-index.js")

PARTS = [
    {"id": 1, "roman": "I", "track": "Foundations", "name": "Mathematical Foundations & Classical Mechanics",
     "chapters": [1, 2, 3, 4, 5, 6],
     "blurb": "Dimensional analysis, vectors & residues · Kinematics, Newton & rockets · Rigid bodies & Kepler · Free-body diagrams · DC/AC circuits · Ray optics"},
    {"id": 2, "roman": "II", "track": "Foundations", "name": "Analytical Mechanics, Oscillations, Waves & Continuum",
     "chapters": [7, 8, 9],
     "blurb": "Euler–Lagrange, Noether & Hamiltonians · Damped/driven oscillators & acoustics · Chaos, bifurcations & Navier–Stokes fluids"},
    {"id": 3, "roman": "III", "track": "Thermal & EM", "name": "Thermodynamics & Statistical Mechanics",
     "chapters": [10, 11, 12],
     "blurb": "Kinetic theory, Carnot & Maxwell relations · Ensembles, Einstein/Debye & quantum gases · Landau phase transitions & renormalization"},
    {"id": 4, "roman": "IV", "track": "Thermal & EM", "name": "Electromagnetism, Circuits & Optics",
     "chapters": [13, 14, 15, 16],
     "blurb": "Gauss, dielectrics & AC phasors · Biot–Savart, Faraday & Maxwell · Fresnel reflection, waveguides & radiation · Wave optics & interferometry"},
    {"id": 5, "roman": "V", "track": "Quantum & Matter", "name": "Special Relativity & Quantum Mechanics",
     "chapters": [17, 18, 19, 20, 21, 22, 23, 24, 25],
     "blurb": "Minkowski & covariant EM · 1D Schrödinger & tunneling · Hydrogen & spin · Perturbation & scattering · WKB · Qubits · Semiconductors · Kerr BHs · Neutrinos"},
    {"id": 6, "roman": "VI", "track": "Quantum & Matter", "name": "Condensed Matter, Nuclear & Subatomic Physics",
     "chapters": [26, 27, 28],
     "blurb": "Crystallography, phonons & Bloch bands · BCS superconductivity & topological insulators · Nuclear binding, decay & the quark model"},
    {"id": 7, "roman": "VII", "track": "Frontiers", "name": "General Relativity, Black Holes & Modern Cosmology",
     "chapters": [29, 30],
     "blurb": "Differential geometry, Einstein field equations & Schwarzschild BHs · FLRW spacetime, inflation, CMB & dark energy"},
    {"id": 8, "roman": "VIII", "track": "Frontiers", "name": "Quantum Field Theory, The Standard Model & Frontiers",
     "chapters": [31, 32],
     "blurb": "Canonical & path-integral QFT, Feynman diagrams & RG flow · Non-Abelian gauge theories, Higgs mechanism & physics beyond the Standard Model"},
    {"id": 9, "roman": "IX", "track": "Frontiers", "name": "Specialized Domains: Continuum, Plasma, Optics, Astro & Biophysics",
     "chapters": [33, 34, 35, 36, 37, 38],
     "blurb": "Elasticity & seismic waves · Compressible flow & shockwaves · Plasma & fusion · Lasers & quantum optics · Stellar structure · Soft matter & biophysics"},
    {"id": 10, "roman": "X", "track": "Frontiers", "name": "Computational Physics, Advanced Math & Doctoral Theory",
     "chapters": [39, 40, 41, 42, 43],
     "blurb": "Numerical simulation & Monte Carlo · Differential forms & Lie groups · Dirac spinors · Effective field theory & instantons · Quantum gravity & AdS/CFT"},
    {"id": 11, "roman": "XI", "track": "Mastery & Reference", "name": "Master Derivations & Formula Compendium",
     "chapters": [44, 45],
     "blurb": "7 canonical step-by-step derivations from Kirchhoff to Dirac · Complete Master Formula Sheet across Parts I–VIII"},
    {"id": 12, "roman": "XII", "track": "Mastery & Reference", "name": "The Zero-to-PhD Problem-Solving Mastery Atlas",
     "chapters": [46, 47],
     "blurb": "Deep problem-solving atlas spanning mechanics, thermal, EM, relativity, quantum, condensed matter, GR & QFT"},
    {"id": 13, "roman": "XIII", "track": "Mastery & Reference", "name": "Deep-Dive Monographs: Math Methods, QED, Many-Body & Thermal GR",
     "chapters": [48, 49, 50, 51],
     "blurb": "Sturm–Liouville & separation of variables · Liénard–Wiechert & QED cross-sections · Lindblad & Hubbard chains · Penrose diagrams & ADM 3+1"},
    {"id": 14, "roman": "XIV", "track": "Mastery & Reference", "name": "The Grand Zero-to-PhD Qualifying Examination Bank",
     "chapters": [52, 53, 54, 55],
     "blurb": "Four complete exam volumes with full worked solutions: High School, Undergraduate, Graduate Core, and PhD Frontiers"},
    {"id": 15, "roman": "XV", "track": "Mastery & Reference", "name": "Experimental Physics, Instrumentation & Marathon Problems",
     "chapters": [56, 57, 58, 59],
     "blurb": "Cryogenics, vacuum & LHC detectors · Spectroscopy & Bayesian inference · Problem-Solving Marathons A & B"},
    {"id": 16, "roman": "XVI", "track": "Mastery & Reference", "name": "The Complete Physics Reference Encyclopedia",
     "chapters": [60, 61, 62, 63],
     "blurb": "40 Landmark Experiments · Encyclopedic A–Z Glossary · Special Functions, Green's Functions & Dimensionless Numbers · Zero-to-PhD Roadmap"},
]

APP_CH_TO_BOOK_CH = {
    1: 1, 2: 2, 3: 3,
    4: 7, 5: 8, 6: 9,
    7: 10, 8: 11, 9: 12,
    10: 13, 11: 14, 12: 15, 13: 16,
    14: 17, 15: 18, 16: 19, 17: 20,
    18: 26, 19: 27, 20: 28,
    21: 29, 22: 30, 23: 31, 24: 32,
}

# Verified Figure captions (Ch 1..32) from List of Figures
FIGURES_META = [
    (1, "1.1", "fig-01-ch1.png", "(a) A 2D flux field displaying positive divergence (source, red) and negative divergence (sink, teal). (b) A pure rotational vortex field with non-zero curl $\\nabla \\times \\mathbf{F} = \\omega\\hat{\\mathbf{z}}$ and zero divergence."),
    (2, "2.1", "fig-02-ch2.png", "(a) Exact numerical projectile trajectories comparing ideal vacuum parabolas ($\\theta = 30^\\circ, 45^\\circ, 60^\\circ$) with quadratic air resistance at $45^\\circ$. (b) Mechanical energy conservation $K + U = E_0$ in vacuum contrasted with irreversible aerodynamic drag dissipation."),
    (3, "3.1", "fig-03-ch3.png", "(a) Keplerian effective potential $V_{\\mathrm{eff}}(r)$ distinguishing circular, elliptical, parabolic, and hyperbolic energy regimes. (b) Exact conic section trajectories sharing a common focus at the central mass $M$."),
    (4, "4.1", "fig-04-ch4.png", "(a) Free-body diagram of a block resting on an inclined plane at angle $\\theta$ showing gravity $mg$, normal force $N$, and static friction $f_s$. (b) Transition from self-adjusting static friction ($f_s = F_{\\mathrm{app}}$) to constant kinetic sliding friction ($f_k = \\mu_k N$) beyond the slip threshold."),
    (5, "5.1", "fig-05-ch5.png", "(a) Exponential charging of an RC circuit showing $63.2\\%$ completion at one time constant $\\tau = RC$. (b) Step response of a series RLC circuit across underdamped, critically damped, and overdamped regimes."),
    (6, "6.1", "fig-06-ch6.png", "(a) Principal ray tracing for a converging thin lens forming a real, inverted image when $s_o > f$. (b) Plot of $s_i/f$ vs. $s_o/f$ showing the hyperbolic transition from real images ($s_o > f$) to virtual magnifying-glass images ($s_o < f$)."),
    (7, "7.1", "fig-07-ch7.png", "(a) Nonlinear pendulum phase space showing librations, rotations, and the separatrix. (b) Double-well Duffing Hamiltonian phase space ($H = \\frac{p^2}{2} - \\frac{q^2}{2} + \\frac{q^4}{4}$) displaying two symmetric potential wells separated by a homoclinic figure-eight separatrix."),
    (8, "8.1", "fig-08-ch8.png", "(a) Driven damped oscillator amplitude resonance across damping ratios $\\zeta$. (b) The first four standing-wave normal modes on a fixed string of length $L$, showing nodes, antinodes, and quantized harmonic frequencies."),
    (9, "9.1", "fig-09-ch9.png", "(a) Logistic map bifurcation diagram showing the universal period-doubling cascade into deterministic chaos ($r_\\infty \\approx 3.57$) and periodic windows. (b) Projection of the Lorenz strange attractor in the $(x, z)$ plane for $\\sigma = 10$, $\\rho = 28$, $\\beta = 8/3$."),
    (10, "10.1", "fig-10-ch10.png", "(a) Reversible Carnot cycle on the $(P, V)$ diagram showing isotherms, adiabats, and enclosed net work $W_{\\mathrm{net}} = \\oint P\\,dV$. (b) Exact Maxwell–Boltzmann molecular speed distributions for $\\mathrm{N}_2$ gas at $100\\text{ K}$, $300\\text{ K}$, and $900\\text{ K}$."),
    (11, "11.1", "fig-11-ch11.png", "(a) Comparison of Fermi–Dirac, Bose–Einstein, and Maxwell–Boltzmann occupation numbers. (b) Quantum heat capacity of crystalline solids comparing the Debye $T^3$ model, Einstein model, and classical Dulong–Petit limit."),
    (12, "12.1", "fig-12-ch12.png", "(a) Landau free energy $F(m)$ illustrating spontaneous $\\mathbb{Z}_2$ symmetry breaking below $T_c$. (b) Exact Onsager 2D Ising spontaneous magnetization ($\\beta = 1/8$) compared to mean-field theory ($\\beta = 1/2$)."),
    (13, "13.1", "fig-13-ch13.png", "(a) Electric dipole field lines and equipotential surfaces (always mutually orthogonal). (b) Series RLC AC current resonance curves illustrating how quality factor $Q$ controls filter selectivity and $-3\\text{ dB}$ bandwidth."),
    (14, "14.1", "fig-14-ch14.png", "(a) Magnetic field streamlines generated by a circular current loop (cross-section showing current emerging at top and entering at bottom). (b) Ferromagnetic $B\\text{–}H$ hysteresis loop highlighting remanent magnetization $B_r$, coercive field $H_c$, and enclosed hysteresis energy loss per cycle."),
    (15, "15.1", "fig-15-ch15.png", "(a) Fresnel reflectances $R_s, R_p$ at an air–glass boundary ($n_1 = 1.0 \\to n_2 = 1.5$), vanishing for $p$-polarization at Brewster's angle $\\theta_B = 56.3^\\circ$. (b) Far-field angular radiation distribution $dP/d\\Omega \\propto \\sin^2\\theta$ for an oscillating electric dipole and quadrupole."),
    (16, "16.1", "fig-16-ch16.png", "(a) Double-slit interference fringes ($d/a = 4$) modulated by the single-slit Fraunhofer envelope. (b) Fabry–Pérot cavity Airy transmission peaks sharpening dramatically as mirror reflectivity $R$ and coefficient of finesse $F$ increase."),
    (17, "17.1", "fig-17-ch17.png", "(a) Minkowski spacetime diagram showing light cones, causal regions, invariant hyperbolas, and boosted coordinate axes $(x', ct')$. (b) Relativistic kinetic energy $(\\gamma - 1)mc^2$ diverging toward infinity as $v \\to c$, compared against Newtonian $\\frac{1}{2}mv^2$."),
    (18, "18.1", "fig-18-ch18.png", "(a) Quantum harmonic oscillator eigenstates $\\psi_n(\\xi)$ and probability densities $|\\psi_n|^2$ ($n = 0 \\dots 4$), demonstrating non-zero zero-point energy and classically forbidden tails. (b) Exact barrier tunneling probability $T(E/V_0)$ and above-barrier transmission resonances."),
    (19, "19.1", "fig-19-ch19.png", "(a) Hydrogen radial probability distributions $a_0 r^2 |R_{n\\ell}(r)|^2$ for $1s, 2s, 2p, 3s, 3d$ orbitals. (b) Quantized energy levels and Lyman (UV), Balmer (Visible), and Paschen (IR) emission series."),
    (20, "20.1", "fig-20-ch20.png", "(a) Exact two-level Rabi oscillation probability $P_2(t)$ at resonance ($\\Delta = 0$, full population inversion) and detuned driving ($\\Delta = \\Omega_0, 2\\Omega_0$). (b) First Born differential scattering cross-section for Yukawa potentials of varying range $\\mu/k$, approaching Rutherford scattering as $\\mu \\to 0$."),
    (21, "21.1", "fig-21-ch21.png", "(a) Graphical eigenvalue intersections for even ($\\tan z$) and odd ($-\\cot z$) bound states in a finite square well ($z_0 = 5.5$). (b) Normalized bound-state wavefunctions showing smooth exponential penetration into the classically forbidden barrier."),
    (22, "22.1", "fig-22-ch22.png", "(a) The Bloch sphere representing pure qubit states $|\\psi\\rangle(\\theta, \\phi)$. (b) Quantum singlet spin correlation $E(\\theta) = -\\cos\\theta$ violating the classical linear local hidden-variable bound (Bell's Theorem)."),
    (23, "23.1", "fig-23-ch23.png", "(a) Exponential rectification of a silicon $p\\text{–}n$ junction diode turning on near $V \\approx 0.65\\text{ V}$. (b) Equilibrium energy-band bending across the depletion zone establishing the built-in barrier $eV_{\\mathrm{bi}}$."),
    (24, "24.1", "fig-24-ch24.png", "(a) Poloidal cross-section of a rapidly rotating Kerr black hole ($a = 0.92M$) illustrating the frame-dragging ergosphere, outer event horizon $r_+$, inner Cauchy horizon $r_-$, and equatorial ring singularity. (b) Horizon radii and prograde/retrograde ISCO radii as a function of dimensionless spin $a/M$."),
    (25, "25.1", "fig-25-ch25.png", "(a) Two-flavor atmospheric neutrino survival and appearance probabilities oscillating with $L/E$. (b) Standard normal probability distribution illustrating $1\\sigma$ ($68.3\\%$), $2\\sigma$ ($95.4\\%$), and $3\\sigma$ ($99.7\\%$) experimental confidence intervals."),
    (26, "26.1", "fig-26-ch26.png", "(a) Nearly-free electron Bloch band structure showing the Bragg-plane bandgap $E_g = 2|U_G|$ separating valence and conduction bands. (b) Exact diatomic lattice phonon dispersion showing acoustic ($\\omega_-$) and optical ($\\omega_+$) branches."),
    (27, "27.1", "fig-27-ch27.png", "(a) BCS superconductor quasiparticle density of states showing the forbidden energy gap $2\\Delta$ and square-root coherence peaks. (b) Type-II superconductor $H\\text{–}T$ phase diagram separating the complete Meissner state, Abrikosov mixed vortex state, and normal metal."),
    (28, "28.1", "fig-28-ch28.png", "(a) Nuclear binding energy per nucleon $B/A$ from the Bethe–Weizsäcker formula, peaking near $^{56}\\mathrm{Fe}$ and explaining both stellar fusion and heavy-element fission. (b) Exact Bateman equation populations for a sequential radioactive decay chain $N_1 \\to N_2 \\to N_3$."),
    (29, "29.1", "fig-29-ch29.png", "(a) Schwarzschild effective potential $V_{\\mathrm{eff}}(r)$ showing plunge trajectories, the critical ISCO at $r = 6M$, and stable circular orbits. (b) Flamm's paraboloid embedding of the $t = \\text{const}$ spatial geometry down to the event horizon $r_s = 2M$."),
    (30, "30.1", "fig-30-ch30.png", "(a) Exact numerical integration of the Friedmann equation for $a(t)$ contrasting our accelerating $\\Lambda$CDM universe against matter-only models. (b) Evolution of radiation ($\\propto a^{-4}$), matter ($\\propto a^{-3}$), and dark energy (const) densities across cosmic history."),
    (31, "31.1", "fig-31-ch31.png", "(a) QED $e^- e^- \\to e^- e^-$ tree-level photon exchange and 1-loop vacuum polarization diagrams. (b) Renormalization group running of the QCD strong coupling $\\alpha_s(Q)$ (asymptotic freedom) vs. QED $\\alpha_{\\mathrm{EM}}(Q)$ (charge screening)."),
    (32, "32.1", "fig-32-ch32.png", "(a) Mexican-hat Higgs potential $V(\\phi) = -\\mu^2|\\phi|^2 + \\lambda|\\phi|^4$ showing the degenerate vacuum manifold (red circle) where electroweak symmetry breaks spontaneously. (b) Master map of physical regimes spanning 65 orders of magnitude from the Planck scale to the Observable Universe."),
]

# Clean structured reference tables replacing fragmented PDF table layouts
TABLES = {
    "6.1": {
        "num": "6.1",
        "caption": "Universal Cartesian Sign Conventions for Thin Lenses and Spherical Mirrors.",
        "headers": ["Parameter", "Positive (+)", "Negative (−)"],
        "rows": [
            ["Focal length $f$", "Converging lens / Concave mirror", "Diverging lens / Convex mirror"],
            ["Object distance $s_o$", "Real object (incoming light side)", "Virtual object (behind element)"],
            ["Image distance $s_i$", "Real image (outgoing light side)", "Virtual image (incoming light side)"],
            ["Magnification $M$", "Upright image", "Inverted image"],
        ],
    },
    "10.1": {
        "num": "10.1",
        "caption": "Thermodynamic potentials, natural variables, exact differentials, and Maxwell relations.",
        "headers": ["Potential", "Definition", "Exact Differential", "Maxwell Relation"],
        "rows": [
            ["Internal Energy $U(S, V)$", "$U$", "$dU = T\\,dS - P\\,dV$", "$(\\partial T/\\partial V)_S = -(\\partial P/\\partial S)_V$"],
            ["Enthalpy $H(S, P)$", "$U + PV$", "$dH = T\\,dS + V\\,dP$", "$(\\partial T/\\partial P)_S = (\\partial V/\\partial S)_P$"],
            ["Helmholtz $F(T, V)$", "$U - TS$", "$dF = -S\\,dT - P\\,dV$", "$(\\partial S/\\partial V)_T = (\\partial P/\\partial T)_V$"],
            ["Gibbs $G(T, P)$", "$U - TS + PV$", "$dG = -S\\,dT + V\\,dP$", "$-(\\partial S/\\partial P)_T = (\\partial V/\\partial T)_P$"],
        ],
    },
    "31.1": {
        "num": "31.1",
        "caption": "Momentum-space Feynman rules for Quantum Electrodynamics (QED).",
        "headers": ["Diagram Element", "Momentum-Space Factor"],
        "rows": [
            ["Internal Fermion Propagator", "$S_F(p) = \\dfrac{i(\\not{p} + m)}{p^2 - m^2 + i\\epsilon}$"],
            ["Internal Photon Propagator (Feynman gauge)", "$D_{F,\\mu\\nu}(q) = \\dfrac{-i\\eta_{\\mu\\nu}}{q^2 + i\\epsilon}$"],
            ["QED Interaction Vertex ($e\\bar{\\psi}\\gamma^\\mu\\psi A_\\mu$)", "$-ie\\gamma^\\mu$"],
            ["External Fermion / Antifermion Lines", "Spinors $u_s(p),\\; \\bar{u}_s(p),\\; v_s(p),\\; \\bar{v}_s(p)$"],
            ["External Photon Lines", "Polarization vectors $\\varepsilon_\\mu(k),\\; \\varepsilon_\\mu^*(k')$"],
            ["Closed Fermion Loop", "Factor $(-1)$, Dirac trace $\\operatorname{Tr}[\\cdots]$, integrate $\\int \\dfrac{d^4 k}{(2\\pi)^4}$"],
        ],
    },
    "45.1": {
        "num": "45.1",
        "caption": "Master Formula Compendium — Parts I–IV (Classical Mechanics, Thermal, EM & Optics).",
        "headers": ["Domain", "Core Governing Law", "Key Physical Meaning / Regime"],
        "rows": [
            ["Newtonian Dynamics", "$\\mathbf{F} = \\dfrac{d\\mathbf{p}}{dt},\\quad \\Delta v = v_{\\mathrm{ex}}\\ln\\!\\left(\\dfrac{m_0}{m_f}\\right)$", "Inertial dynamics & variable-mass rockets"],
            ["Rotating Frames", "$m\\mathbf{a}_r = \\mathbf{F} - 2m\\boldsymbol{\\Omega}\\times\\mathbf{v} - m\\boldsymbol{\\Omega}\\times(\\boldsymbol{\\Omega}\\times\\mathbf{r})$", "Coriolis cyclones & Foucault precession"],
            ["Kepler Gravitation", "$r(\\phi) = \\dfrac{p}{1 + e\\cos\\phi},\\quad T^2 = \\dfrac{4\\pi^2 a^3}{GM}$", "Conic orbits & planetary periods"],
            ["Analytical Mechanics", "$\\dfrac{d}{dt}\\dfrac{\\partial L}{\\partial \\dot{q}_i} - \\dfrac{\\partial L}{\\partial q_i} = 0,\\quad \\dot{q}_i = \\dfrac{\\partial H}{\\partial p_i},\\; \\dot{p}_i = -\\dfrac{\\partial H}{\\partial q_i}$", "Least action $\\delta S = 0$ & phase-space flow"],
            ["Noether's Theorem", "$Q = \\sum_i \\dfrac{\\partial L}{\\partial \\dot{q}_i}\\delta q_i - F,\\quad \\dfrac{dQ}{dt} = 0$", "Continuous symmetries $\\leftrightarrow$ conservation"],
            ["Waves & Acoustics", "$\\partial_t^2 y = v^2\\partial_x^2 y,\\quad f_n = n\\dfrac{v}{2L},\\quad v_g = \\dfrac{d\\omega}{dk}$", "Standing harmonics & wave-packet speed"],
            ["Fluid Dynamics", "$\\rho(\\partial_t\\mathbf{u} + \\mathbf{u}\\cdot\\nabla\\mathbf{u}) = -\\nabla p + \\mu\\nabla^2\\mathbf{u},\\quad \\mathrm{Re} = \\dfrac{UL}{\\nu}$", "Navier–Stokes, Poiseuille & turbulence"],
            ["Thermodynamics", "$dU = T\\,dS - P\\,dV + \\mu\\,dN,\\quad \\eta_C = 1 - \\dfrac{T_C}{T_H}$", "Energy, entropy & Carnot efficiency limit"],
            ["Stat Mech", "$Z = \\sum e^{-\\beta E_i},\\quad F = -k_B T\\ln Z,\\quad \\langle n\\rangle = \\dfrac{1}{e^{\\beta(\\varepsilon - \\mu)} \\pm 1}$", "Partition functions, FD/BE quantum gases"],
            ["Electrostatics & AC", "$\\nabla\\cdot\\mathbf{E} = \\dfrac{\\rho}{\\varepsilon_0},\\quad \\nabla^2 V = -\\dfrac{\\rho}{\\varepsilon_0},\\quad Z_{\\mathrm{RLC}} = R + i\\!\\left(\\omega L - \\dfrac{1}{\\omega C}\\right)$", "Gauss's law, Poisson eq. & AC resonance"],
            ["Electrodynamics", "$\\nabla\\times\\mathbf{E} = -\\partial_t\\mathbf{B},\\quad \\nabla\\times\\mathbf{B} = \\mu_0\\mathbf{J} + \\mu_0\\varepsilon_0\\partial_t\\mathbf{E}$", "Maxwell unification & Poynting flux $\\mathbf{S}$"],
            ["Optics", "$\\dfrac{1}{s_o} + \\dfrac{1}{s_i} = \\dfrac{1}{f},\\quad \\theta_B = \\arctan\\!\\left(\\dfrac{n_2}{n_1}\\right),\\quad \\theta_{\\min} = \\dfrac{1.22\\lambda}{D}$", "Lenses, Brewster polarization & diffraction"],
        ],
    },
    "45.2": {
        "num": "45.2",
        "caption": "Master Formula Compendium — Parts V–VIII (Relativity, Quantum, Condensed Matter, GR & QFT).",
        "headers": ["Domain", "Core Governing Law", "Key Physical Meaning / Regime"],
        "rows": [
            ["Special Relativity", "$ds^2 = -c^2 dt^2 + d\\mathbf{r}^2,\\quad E^2 = (pc)^2 + (mc^2)^2$", "Minkowski invariance & mass–energy"],
            ["Covariant EM", "$\\partial_\\mu F^{\\mu\\nu} = \\mu_0 J^\\nu,\\quad S = \\int\\!\\left(-\\dfrac{1}{4\\mu_0}F_{\\mu\\nu}F^{\\mu\\nu} - J^\\mu A_\\mu\\right)d^4 x$", "Unified relativistic field tensor"],
            ["Quantum Mechanics", "$i\\hbar\\partial_t|\\psi\\rangle = \\hat{H}|\\psi\\rangle,\\quad \\Delta A\\Delta B \\geq \\dfrac{1}{2}|\\langle[\\hat{A}, \\hat{B}]\\rangle|$", "Unitary evolution & uncertainty bound"],
            ["QHO & Hydrogen", "$E_n^{\\mathrm{HO}} = \\!\\left(n + \\dfrac{1}{2}\\right)\\!\\hbar\\omega,\\quad E_n^{\\mathrm{H}} = -\\dfrac{13.6\\text{ eV}}{n^2}$", "Ladder algebra & atomic spectra"],
            ["Advanced QM", "$\\Gamma_{i\\to f} = \\dfrac{2\\pi}{\\hbar}|\\langle f|\\hat{V}|i\\rangle|^2\\rho(E_f),\\quad K = \\int\\mathcal{D}x\\,e^{iS/\\hbar}$", "Fermi's Golden Rule & Feynman path integral"],
            ["Condensed Matter", "$\\psi_{n\\mathbf{k}} = e^{i\\mathbf{k}\\cdot\\mathbf{r}}u_{n\\mathbf{k}},\\quad \\Delta(0) \\approx 2\\hbar\\omega_D e^{-1/[N(0)V]}$", "Bloch bands, BCS gap & Chern topology"],
            ["Nuclear Physics", "$B = a_V A - a_S A^{2/3} - a_C\\dfrac{Z(Z-1)}{A^{1/3}} - a_A\\dfrac{(A-2Z)^2}{A} + \\delta$", "Liquid-drop binding, fission & fusion"],
            ["General Relativity", "$R_{\\mu\\nu} - \\dfrac{1}{2}Rg_{\\mu\\nu} + \\Lambda g_{\\mu\\nu} = \\dfrac{8\\pi G}{c^4}T_{\\mu\\nu}\\quad\\!\\left(r_s = \\dfrac{2GM}{c^2}\\right)$", "Spacetime curvature & black holes"],
            ["Black Hole Thermo", "$T_H = \\dfrac{\\hbar c^3}{8\\pi G M k_B},\\quad S_{\\mathrm{BH}} = \\dfrac{k_B c^3 A}{4G\\hbar}$", "Hawking radiation & holographic area law"],
            ["Cosmology", "$H^2 = \\dfrac{8\\pi G}{3}\\rho - \\dfrac{kc^2}{a^2} + \\dfrac{\\Lambda c^2}{3},\\quad \\rho \\propto a^{-3(1+w)}$", "FLRW expansion, CMB & $\\Lambda$CDM"],
            ["Quantum Field Theory", "$(i\\gamma^\\mu\\partial_\\mu - m)\\psi = 0,\\quad Z[J] = \\int\\mathcal{D}\\phi\\,e^{i\\int(\\mathcal{L}+J\\phi)}$", "Dirac spinors, Feynman rules & RG $\\beta(g)$"],
            ["Standard Model", "$SU(3)_C\\times SU(2)_L\\times U(1)_Y \\xrightarrow{\\text{Higgs}} SU(3)_C\\times U(1)_{\\mathrm{EM}}$", "Yang–Mills forces & electroweak masses"],
        ],
    },
    "57.1": {
        "num": "57.1",
        "caption": "Core experimental probes of structure, dynamics, and quantum states.",
        "headers": ["Technique", "Physical Mechanism", "Primary Information Extracted"],
        "rows": [
            ["X-Ray / Neutron Diffraction", "Bragg/Laue elastic scattering ($2d\\sin\\theta = m\\lambda$)", "Crystal lattice geometry, magnetic order (neutrons)"],
            ["ARPES (Photoemission)", "Photoelectric effect resolving $(E, \\mathbf{k})$", "Direct image of electronic band structure $E(\\mathbf{k})$ & Fermi surfaces"],
            ["Raman / FTIR Spectroscopy", "Inelastic photon–phonon / vibrational scattering", "Molecular bond frequencies & optical phonon modes"],
            ["NMR / ESR", "Resonant RF spin-flip absorption in static $B_0$", "Local chemical environment, protein 3D structure, MRI"],
            ["TEM / STEM", "100–300 keV de Broglie electron wave imaging", "Sub-angstrom atomic lattice imaging"],
            ["STM / AFM", "Exponential quantum tunneling / van der Waals tip force", "Local electronic density of states & surface topography"],
            ["Optical Tweezers", "Dielectric dipole gradient force in focused laser", "Piconewton manipulation of DNA & molecular motors"],
        ],
    },
    "60.1": {
        "num": "60.1",
        "caption": "Classical, Thermal & Electromagnetic Milestone Experiments (1589–1900).",
        "headers": ["Year", "Experiment", "Core Measurement / Discovery", "Theoretical Impact"],
        "rows": [
            ["1589", "Galileo Inclined Plane", "Constant gravitational acceleration independent of mass", "Kinematics & Weak Equivalence Principle"],
            ["1666", "Newton Prism Dispersion", "White sunlight splits into continuous spectrum", "Physical optics & color theory"],
            ["1798", "Cavendish Torsion Balance", "Direct measurement of $G$ and Earth's density", "Universal gravitation calibrated"],
            ["1801", "Young Double-Slit", "Optical interference fringes behind two narrow slits", "Established wave nature of light"],
            ["1820", "Ørsted Compass Needle", "Electric current deflects magnetic needle", "Unified electricity and magnetism"],
            ["1831", "Faraday Induction", "Moving magnet induces current in copper coil", "Faraday's law & electrical generators"],
            ["1843", "Joule Paddle Wheel", "Mechanical work converts quantitatively to heat", "First Law of Thermodynamics"],
            ["1851", "Foucault Pendulum", "Slow precession of pendulum plane ($24\\text{ h}/\\sin\\lambda$)", "Direct proof of Earth's rotation"],
            ["1887", "Hertz Spark-Gap Radio", "Generated and detected radio waves at speed $c$", "Confirmed Maxwell's EM wave theory"],
            ["1887", "Michelson–Morley", "Null shift in interferometer arms vs. Earth's orbit", "Ruled out luminiferous aether $\\to$ SR"],
            ["1895", "Röntgen X-Rays", "Penetrating high-frequency EM radiation", "Medical imaging & crystallography"],
            ["1897", "J. J. Thomson Cathode Rays", "Measured $e/m_e$ of negatively charged corpuscles", "Discovery of the electron"],
            ["1900", "Rubens–Kurlbaum Blackbody", "Precision IR/UV thermal emission spectra", "Forced Planck's quantum $E = h\\nu$"],
        ],
    },
    "60.2": {
        "num": "60.2",
        "caption": "Quantum, Nuclear, Relativistic & Frontier Milestone Experiments (1909–Present).",
        "headers": ["Year", "Experiment", "Core Measurement / Discovery", "Theoretical Impact"],
        "rows": [
            ["1909", "Millikan Oil Drop", "Discrete droplets carry integer multiples of $e$", "Quantization of electric charge"],
            ["1911", "Rutherford Gold Foil", "Backscattering of $\\alpha$-particles off gold atoms", "Discovery of the compact atomic nucleus"],
            ["1911", "Kamerlingh Onnes Hg", "Zero electrical resistance in Hg below $4.2\\text{ K}$", "Discovery of superconductivity"],
            ["1919", "Eddington Solar Eclipse", "Starlight deflected $1.75''$ near Sun's limb", "Confirmed Einstein's General Relativity"],
            ["1922", "Stern–Gerlach Silver", "Silver beam splits into two discrete spots", "Discovery of quantum spin-$1/2$"],
            ["1923", "Compton X-Ray Scattering", "Wavelength shift $\\Delta\\lambda = \\frac{h}{m_e c}(1 - \\cos\\theta)$", "Proved photons carry momentum $p = h/\\lambda$"],
            ["1927", "Davisson–Germer", "Electron diffraction off crystalline nickel", "Confirmed de Broglie matter waves"],
            ["1929", "Hubble Galaxy Redshifts", "Linear velocity–distance law $v = H_0 d$", "Expanding universe & Big Bang"],
            ["1932", "Anderson Positron Track", "Cloud-chamber electron track curving opposite way", "Confirmed Dirac antimatter"],
            ["1947", "Lamb–Retherford Shift", "$1057\\text{ MHz}$ split between H $2S_{1/2}$ and $2P_{1/2}$", "Launched renormalized QED"],
            ["1956", "Cowan–Reines Neutrino", "Inverse $\\beta$-decay at Savannah River reactor", "First direct detection of neutrinos"],
            ["1957", "C. S. Wu $^{60}\\mathrm{Co}$ Decay", "Asymmetric $\\beta$ emission vs. nuclear spin", "Proved weak force violates parity $P$"],
            ["1964", "Penzias–Wilson Horn", "Isotropic $2.7\\text{ K}$ microwave sky glow", "Discovery of Cosmic Microwave Background"],
            ["1968", "SLAC Deep Inelastic", "Point-like scattering inside high-energy protons", "Direct proof of quarks (partons)"],
            ["1974", "Hulse–Taylor Pulsar", "Binary pulsar orbital decay matching GR to $0.2\\%$", "First indirect proof of gravitational waves"],
            ["1980", "von Klitzing IQHE", "Hall conductance quantized to $\\nu e^2/h$", "Topological quantum matter"],
            ["1982", "Aspect Bell Test", "Violated CHSH inequality with fast-switching polarizers", "Ruled out local hidden variables"],
            ["1995", "Cornell–Wieman–Ketterle", "Bose–Einstein condensation in $^{87}\\mathrm{Rb} / ^{23}\\mathrm{Na}$", "Macroscopic coherent matter waves"],
            ["1998", "Supernova Cosmology", "Distant Type Ia supernovae dimmer than expected", "Discovery of accelerating dark energy"],
            ["1998", "Super-Kamiokande", "Zenith-angle deficit of atmospheric $\\nu_\\mu$", "Neutrino oscillations & non-zero mass"],
            ["2012", "ATLAS & CMS (LHC)", "$5\\sigma$ resonance at $125.1\\text{ GeV}$ in $\\gamma\\gamma, ZZ^*$", "Discovery of the Higgs boson"],
            ["2015", "LIGO–Virgo GW150914", "Direct $10^{-21}$ strain chirp from binary BH merger", "Dawn of gravitational-wave astronomy"],
            ["2019", "Event Horizon Telescope", "VLBI $1.3\\text{ mm}$ image of M87* shadow ring", "Direct visual confirmation of photon ring"],
        ],
    },
    "62.1": {
        "num": "62.1",
        "caption": "Core orthogonal polynomials and special functions appearing across physics.",
        "headers": ["Function", "Defining ODE / Formula", "Primary Physical Role"],
        "rows": [
            ["Legendre $P_\\ell(x)$", "$(1-x^2)y'' - 2xy' + \\ell(\\ell+1)y = 0$", "Spherical multipoles, electrostatics, gravity"],
            ["Spherical Harmonics $Y_\\ell^m$", "$\\hat{L}^2 Y_\\ell^m = \\hbar^2\\ell(\\ell+1)Y_\\ell^m$", "Atomic orbitals, CMB angular power spectrum"],
            ["Hermite $H_n(x)$", "$y'' - 2xy' + 2ny = 0$", "Quantum harmonic oscillator eigenstates"],
            ["Assoc. Laguerre $L_k^\\alpha(x)$", "$xy'' + (\\alpha + 1 - x)y' + ky = 0$", "Hydrogen atom radial wavefunctions"],
            ["Bessel $J_\\nu(x)$", "$x^2 y'' + xy' + (x^2 - \\nu^2)y = 0$", "Cylindrical waveguides, circular drumheads, Airy disk"],
            ["Airy $\\mathrm{Ai}(x)$", "$y'' - xy = 0$", "WKB turning points, quantum bouncer in gravity"],
            ["Gamma $\\Gamma(z)$", "$\\int_0^\\infty t^{z-1}e^{-t}\\,dt$", "$d$-dimensional spheres, QFT dim-reg loops"],
            ["Riemann Zeta $\\zeta(s)$", "$\\sum_{n=1}^\\infty n^{-s}$", "Blackbody $\\zeta(4) = \\pi^4/90$, BEC $\\zeta(3/2) \\approx 2.612$, Casimir"],
        ],
    },
    "62.2": {
        "num": "62.2",
        "caption": "Exact Green's functions solving the core linear partial differential equations of physics.",
        "headers": ["Equation / Operator", "Exact Green's Function $G$", "Domain"],
        "rows": [
            ["3D Poisson ($\\nabla^2 G = \\delta^{(3)}(\\mathbf{r})$)", "$-\\dfrac{1}{4\\pi r}$", "Electrostatics & Newtonian gravity"],
            ["3D Screened Poisson ($(\\nabla^2 - m^2)G = \\delta^{(3)}$)", "$-\\dfrac{e^{-mr}}{4\\pi r}$", "Yukawa nuclear force & Debye plasma"],
            ["3D Helmholtz ($(\\nabla^2 + k^2)G = \\delta^{(3)}$)", "$-\\dfrac{e^{\\pm ikr}}{4\\pi r}$", "EM radiation & quantum scattering"],
            ["1D Diffusion ($(\\partial_t - D\\partial_x^2)G = \\delta(x)\\delta(t)$)", "$\\dfrac{\\Theta(t)}{\\sqrt{4\\pi Dt}}\\exp\\!\\left(-\\dfrac{x^2}{4Dt}\\right)$", "Heat conduction & Brownian motion"],
            ["3D Wave ($\\Box G = \\delta^{(4)}(x)$)", "$-\\dfrac{\\delta(t - r/c)}{4\\pi r}$", "Retarded EM & gravitational waves"],
            ["QFT Klein–Gordon ($(\\Box + m^2)G_F = i\\delta^{(4)}$)", "$\\int \\dfrac{d^4 p}{(2\\pi)^4}\\dfrac{ie^{-ip\\cdot x}}{p^2 - m^2 + i\\epsilon}$", "Relativistic Feynman propagator"],
        ],
    },
    "62.3": {
        "num": "62.3",
        "caption": "The 15 Great Dimensionless Numbers governing physical regimes from fluids to quantum gravity.",
        "headers": ["Number", "Definition", "Physical Ratio / Transition"],
        "rows": [
            ["Fine-Structure $\\alpha$", "$e^2/(4\\pi\\varepsilon_0\\hbar c) \\approx 1/137.036$", "Strength of electromagnetic coupling"],
            ["Strong Coupling $\\alpha_s(M_Z)$", "$g_s^2/(4\\pi) \\approx 0.118$", "Strength of QCD quark–gluon force"],
            ["Gravitational $\\alpha_G$", "$Gm_p^2/(\\hbar c) \\approx 5.9\\times 10^{-39}$", "Gravity vs. quantum scale (sets $M_{\\mathrm{Ch}}$)"],
            ["Reynolds $\\mathrm{Re}$", "$\\rho UL/\\mu$", "Inertial advection vs. viscous diffusion"],
            ["Mach $M$", "$u/c_s$", "Flow speed vs. local speed of sound"],
            ["Froude $\\mathrm{Fr}$", "$u/\\sqrt{gL}$", "Flow inertia vs. gravitational wave speed"],
            ["Prandtl $\\mathrm{Pr}$", "$\\nu/\\alpha_{\\mathrm{th}}$", "Momentum diffusivity vs. thermal diffusivity"],
            ["Rayleigh $\\mathrm{Ra}$", "$g\\beta\\Delta T L^3/(\\nu\\alpha_{\\mathrm{th}})$", "Buoyancy vs. dissipation (onset of convection)"],
            ["Knudsen $\\mathrm{Kn}$", "$\\lambda_{\\mathrm{mfp}}/L$", "Mean free path vs. system size (continuum limit)"],
            ["Magnetic Reynolds $\\mathrm{Re}_m$", "$\\mu_0\\sigma UL$", "Field advection vs. resistive diffusion in MHD"],
            ["Plasma Beta $\\beta_p$", "$p/(B^2/2\\mu_0)$", "Thermal gas pressure vs. magnetic pressure"],
            ["Ginzburg–Landau $\\kappa_{\\mathrm{GL}}$", "$\\lambda_L/\\xi$", "Type-I ($< 1/\\sqrt{2}$) vs. Type-II ($> 1/\\sqrt{2}$) SC"],
            ["Quality Factor $Q$", "$\\omega_0/\\Delta\\omega = 1/(2\\zeta)$", "Stored energy vs. cycle loss in oscillators"],
            ["Fresnel Number $N_F$", "$a^2/(\\lambda L)$", "Near-field Fresnel vs. far-field Fraunhofer optics"],
            ["Péclet $\\mathrm{Pe}$", "$UL/D$", "Advective transport vs. diffusive spreading"],
        ],
    },
    "63.1": {
        "num": "63.1",
        "caption": "Structured progression from zero background to active PhD-level research.",
        "headers": ["Stage", "Chapters to Master", "Math Prerequisites", "Target Milestone"],
        "rows": [
            ["Stage 1: Zero / High School", "Ch. 1–4, 6–7, 9, 12–14, Exam Vol. I", "Algebra, trig, single-variable calculus", "Free-body diagrams, circuits, ray optics, conservation laws"],
            ["Stage 2: Early Undergrad", "Ch. 5, 8, 10–11, 15–16, 18–20", "Multivariable calculus, linear algebra, ODEs", "Maxwell's equations, waves, thermo, 1D/3D Schrödinger"],
            ["Stage 3: Upper Undergrad", "Ch. 17, 21–24, 27–28, Exam Vol. II", "Vector calculus, PDEs, complex residues", "Lagrangians, Stat Mech, Griffiths EM, Hydrogen & Spin"],
            ["Stage 4: Graduate Core", "Ch. 25–26, 29–32, 33–38, Exam Vol. III", "Tensors, differential forms, Hilbert spaces", "Jackson EM, Sakurai QM, Pathria Stat Mech, GR & Cosmology"],
            ["Stage 5: PhD Frontiers", "Ch. 39–42, Mastery Atlas II, Exam Vol. IV", "Lie groups, fiber bundles, functional integrals", "QFT loops, Yang–Mills, Higgs, BCS/Topology, Quantum Gravity"],
        ],
    },
    "B.1": {
        "num": "B.1",
        "caption": "Fundamental Physical Constants (CODATA / SI Exact Definitions).",
        "headers": ["Quantity", "Symbol", "Value", "SI Units"],
        "rows": [
            ["Speed of light in vacuum", "$c$", "$2.99792458 \\times 10^8$ (exact)", "$\\mathrm{m\\,s^{-1}}$"],
            ["Planck constant", "$h$", "$6.62607015 \\times 10^{-34}$ (exact)", "$\\mathrm{J\\,s}$"],
            ["Reduced Planck constant", "$\\hbar$", "$1.054571817 \\times 10^{-34}$", "$\\mathrm{J\\,s}$"],
            ["Elementary charge", "$e$", "$1.602176634 \\times 10^{-19}$ (exact)", "$\\mathrm{C}$"],
            ["Boltzmann constant", "$k_B$", "$1.380649 \\times 10^{-23}$ (exact)", "$\\mathrm{J\\,K^{-1}}$"],
            ["Newtonian gravitational constant", "$G$", "$6.67430 \\times 10^{-11}$", "$\\mathrm{m^3\\,kg^{-1}\\,s^{-2}}$"],
            ["Vacuum permittivity", "$\\varepsilon_0$", "$8.8541878188 \\times 10^{-12}$", "$\\mathrm{F\\,m^{-1}}$"],
            ["Vacuum permeability", "$\\mu_0$", "$1.25663706127 \\times 10^{-6}$", "$\\mathrm{N\\,A^{-2}}$"],
            ["Fine-structure constant", "$\\alpha$", "$1/137.035999177$", "dimensionless"],
            ["Electron rest mass", "$m_e$", "$9.10938371 \\times 10^{-31}\\; (0.511\\text{ MeV}/c^2)$", "$\\mathrm{kg}$"],
            ["Proton rest mass", "$m_p$", "$1.67262193 \\times 10^{-27}\\; (938.27\\text{ MeV}/c^2)$", "$\\mathrm{kg}$"],
            ["Bohr radius", "$a_0$", "$5.29177211 \\times 10^{-11}$", "$\\mathrm{m}$"],
            ["Rydberg energy", "$R_y$", "$13.60569312$", "$\\mathrm{eV}$"],
            ["Stefan–Boltzmann constant", "$\\sigma$", "$5.67037442 \\times 10^{-8}$", "$\\mathrm{W\\,m^{-2}\\,K^{-4}}$"],
            ["Avogadro constant", "$N_A$", "$6.02214076 \\times 10^{23}$ (exact)", "$\\mathrm{mol^{-1}}$"],
            ["Planck length", "$\\ell_P$", "$1.616255 \\times 10^{-35}$", "$\\mathrm{m}$"],
            ["Planck mass", "$m_P$", "$2.176434 \\times 10^{-8}\\; (1.22 \\times 10^{19}\\text{ GeV}/c^2)$", "$\\mathrm{kg}$"],
        ],
    },
}


def md_runs(text):
    """Convert string containing $...$ inline math into typed runs."""
    runs = []
    for part in re.split(r"(\$[^$]+\$)", str(text or "")):
        if not part:
            continue
        if len(part) >= 2 and part.startswith("$") and part.endswith("$"):
            runs.append({"k": "math", "latex": part[1:-1]})
        else:
            runs.append({"k": "text", "v": part})
    return runs


def make_table_block(key):
    t = TABLES[key]
    return {
        "type": "table",
        "num": t["num"],
        "caption": md_runs(t["caption"]),
        "headers": [md_runs(h) for h in t["headers"]],
        "rows": [[md_runs(cell) for cell in row] for row in t["rows"]],
    }


def ensure_inputs():
    if os.path.exists(XML) and os.path.exists(P1):
        return
    if not os.path.exists(PDF):
        raise SystemExit(f"Physics PDF not found: {PDF}")
    os.makedirs(WORK, exist_ok=True)
    print("Extracting Physics PDF XML & outline...", flush=True)
    subprocess.run(["pdftohtml", "-xml", "-noframes", "-i", "-hidden", "-q", PDF, os.path.join(WORK, "doc")], check=True)
    subprocess.run(["pdftohtml", "-i", "-noframes", "-q", "-f", "1", "-l", "1", PDF, os.path.join(WORK, "p1")], check=True)


def load_physics_outline():
    """Parse p1.html bookmarks into chapters & sections."""
    with open(P1, encoding="utf-8", errors="replace") as fh:
        doc = fh.read()
    i = doc.find('<a name="outline">')
    if i < 0:
        return []
    items = re.findall(r'<li><a href="[^"]*">(.*?)</a>', doc[i:], re.S)
    return [_html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in items if t.strip()]


def collapse_small_caps(s):
    """Collapse LaTeX small-caps spacing like 'I NTUITION F IRST' -> 'INTUITION FIRST'."""
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\b([A-Z])\s+([A-Z]{2,})\b", r"\1\2", s)
    return s


def strip_physics_chrome(items):
    """Remove running header and footer page numbers while normalizing PazoMath baselines."""
    keep = []
    for it in items:
        if it.top < 62:
            continue
        t = it.text.strip()
        if it.top > 888 and it.size <= 16.5 and t.isdigit() and 250 <= it.left <= 390:
            continue
        # PazoMath Greek/symbol bounding boxes sit ~4px lower than Palatino/CMR baselines
        if it.family == "PazoMath" and it.size >= 15.0:
            it.top -= 4
        keep.append(it)
    return keep


def sanitize_tex(tex):
    """Clean minor extraction quirks so 100% of KaTeX spans render without error."""
    t = str(tex or "").strip()
    if t in ("\\", r"\ ", "¯", ""):
        return ""
    t = t.replace("̸=", r"\neq ").replace("̸", "")
    t = t.replace("¯h", r"\hbar ").replace("¯ h", r"\hbar ").replace(r"\bar{h}", r"\hbar ")
    t = t.replace("¯", "")
    t = re.sub(r"\b([A-Za-z])\\bar\b", r"\\bar{\1}", t)
    t = re.sub(r"\\hat\s+([A-Za-z])", r"\\hat{\1}", t)
    t = re.sub(r"\^\{'\}'", "'", t)
    t = re.sub(r"\^\{([^}]+)\}\s*\^\{([^}]+)\}", r"^{\1 \2}", t)
    t = t.replace("◦", r"^\circ ")
    t = t.replace("′′", "''").replace("′", "'")
    t = t.replace("−", "-")
    t = t.replace("–", "--").replace("—", "---")
    t = t.replace(r"\mathbb{E}\}", r"\mathbb{E}")
    t = re.sub(r"\\text\{([^}]*?)\\$", r"\\text{\1}", t)
    t = re.sub(r"^\\+\s*$", "", t)
    # Remove trailing lone backslash not followed by a command
    if t.endswith("\\") and not t.endswith("\\\\"):
        t = t[:-1].rstrip()
    # Balance braces if an unmatched { or } snuck in from a line break
    opens = t.count("{") - t.count("\\{")
    closes = t.count("}") - t.count("\\}")
    if opens > closes:
        t += "}" * (opens - closes)
    elif closes > opens:
        diff = closes - opens
        for _ in range(diff):
            idx = t.rfind("}")
            if idx >= 0 and (idx == 0 or t[idx - 1] != "\\"):
                t = t[:idx] + t[idx + 1:]
    # Strip trailing dangling \right or \left without mate
    if r"\left" in t and r"\right" not in t:
        t = t.replace(r"\left", "")
    if r"\right" in t and r"\left" not in t:
        t = t.replace(r"\right", "")
    return t.strip()


def sanitize_runs(runs):
    out = []
    for r in runs or []:
        if r.get("k") == "math":
            lt = sanitize_tex(r.get("latex", ""))
            if lt:
                out.append({"k": "math", "latex": lt})
        elif r.get("k") == "text":
            v = str(r.get("v", ""))
            if v:
                out.append({"k": "text", "v": v, **({"b": True} if r.get("b") else {})})
        else:
            out.append(r)
    return out


# Regexes for Physics blocks
SEC_HEAD_RE = re.compile(r"^(\d{1,2}\.\d{1,2})\s+(.+)$")
WORKED_RE = re.compile(r"^Worked Example\s+(\d+\.\d+)\s*:\s*(.*)$")
GRADED_HEAD_RE = re.compile(r"^Graded Problem Set\s*[—–-]\s*Chapter\s+(\d+)")
GRADED_ITEM_RE = re.compile(r"^(\d{1,2})\.\s+(\[(?:Basic|Undergraduate|Graduate\s*/\s*PhD)\])\s*(.*)$")
APP_SOL_ITEM_RE = re.compile(r"^(\d+\.\d+)\s+(\[(?:Basic|Undergraduate|Graduate\s*/\s*PhD)\])\s*(.*)$")
FIG_CAP_RE = re.compile(r"^Figure\s+(\d+\.1)\s*:\s*(.*)$")
TABLE_CAP_RE = re.compile(r"^Table\s+([0-9B]+\.\d+)\s*:\s*(.*)$")
LABEL_RE = re.compile(r"^(Problem|Solution)\s*:\s*(.*)$")


def parse_pages_to_chapters(pages):
    """Stream all pages from Part I onward into raw structured chapters + Appendices."""
    chapters = []
    cur_ch = None
    cur_sec = None
    cur_part = 1
    part_map = {c: p["id"] for p in PARTS for c in p["chapters"]}

    fig_lookup = {ch: (num, src, cap) for ch, num, src, cap in FIGURES_META}

    # Track whether we are skipping fragmented PDF text inside a known figure caption or table
    skip_until_y_or_block = False
    skip_table_page = False

    TABLE_PAGES = {72: "6.1", 99: "10.1", 204: "31.1", 273: "45.1", 274: "45.2",
                   346: "57.1", 367: "60.1", 368: "60.2", 378: "62.1", 379: "62.2",
                   380: "62.3", 382: "63.1", 406: "B.1"}

    pending = None

    def target_blocks():
        if cur_sec is not None:
            return cur_sec["blocks"]
        return cur_ch["intro"]

    def flush_pending():
        nonlocal pending
        if pending is None:
            return
        pending["runs"] = sanitize_runs(pending.get("runs") or [])
        if pending["type"] == "para" and not pending["runs"]:
            pending = None
            return
        target_blocks().append(pending)
        pending = None

    for p in pages:
        if p.num < 35:
            continue
        items = strip_physics_chrome(p.items)
        if not items:
            continue

        # Detect Chapter / Appendix / Part title page via big bold text (size >= 30)
        big = [it for it in items if it.size >= 30 and it.bold]
        if big:
            big_txt = " ".join(it.text for it in sorted(big, key=lambda x: (x.top, x.left))).strip()
            m_part = re.match(r"^Part\s+([IVX]+)\b", big_txt)
            if m_part:
                flush_pending()
                continue
            m_ch = re.match(r"^Chapter\s+(\d+)\s+(.+)$", big_txt)
            m_app = re.match(r"^Appendix\s+([AB])\s+(.+)$", big_txt)
            if m_ch or m_app:
                flush_pending()
                ch_num = int(m_ch.group(1)) if m_ch else m_app.group(1)
                raw_title = (m_ch.group(2) if m_ch else m_app.group(2)).strip()
                cur_ch = {
                    "num": ch_num,
                    "title": raw_title,
                    "part": part_map.get(ch_num, 16 if ch_num in ("A", "B") else 1),
                    "page": p.num,
                    "intro": [],
                    "sections": [],
                }
                chapters.append(cur_ch)
                cur_sec = None
                # Process remaining non-big items on this chapter opener page (e.g. INTUITION FIRST!)
                max_big_top = max(it.top for it in big) + 40
                items = [it for it in items if it.top > max_big_top and not (it.size >= 30 and it.bold)]
                if not items:
                    continue

        if cur_ch is None:
            continue

        # If this page hosts one of the 13 reference tables, emit clean table block and skip fragmented rows
        table_key = TABLE_PAGES.get(p.num)

        words = docbuild.page_words(items)
        lines = docbuild.build_lines(words)

        inserted_table = False

        li = 0
        while li < len(lines):
            ln = lines[li]
            ws = ln["ws"]
            if not ws:
                li += 1
                continue
            alltext = " ".join(w.t for w in ws).strip()
            collapsed = collapse_small_caps(alltext)
            first = ws[0]

            # Ch. 61 A-Z Glossary: preserve bold term prefix separately from definition
            if cur_ch["num"] == 61 and first.bold and first.size >= 16:
                flush_pending()
                bold_words = []
                idx_rest = 0
                while idx_rest < len(ws) and ws[idx_rest].bold and ws[idx_rest].role == "text":
                    bold_words.append(ws[idx_rest].t)
                    idx_rest += 1
                term = " ".join(bold_words).strip()
                rest_runs = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[idx_rest:]))
                pending = {
                    "type": "para",
                    "glossaryTerm": term,
                    "runs": [{"k": "text", "v": term + " ", "b": True}] + rest_runs,
                    "indent": first.l,
                    "last": ln["top"],
                }
                li += 1
                continue

            # Table handling on known table pages
            if table_key and TABLE_CAP_RE.match(alltext):
                flush_pending()
                if not inserted_table:
                    target_blocks().append(make_table_block(table_key))
                    inserted_table = True
                # Skip remaining table rows on this page until a non-table block (e.g. Worked Example or Section)
                li += 1
                while li < len(lines):
                    nxt_txt = " ".join(w.t for w in lines[li]["ws"]).strip()
                    if (WORKED_RE.match(nxt_txt) or SEC_HEAD_RE.match(nxt_txt)
                            or collapse_small_caps(nxt_txt).startswith("INTUITION FIRST")):
                        break
                    li += 1
                continue

            # Figure caption replacement -> emit clean high-res figure plate
            m_fig = FIG_CAP_RE.match(alltext)
            if m_fig:
                flush_pending()
                fnum = m_fig.group(1)
                ch_f = int(fnum.split(".")[0])
                if ch_f in fig_lookup:
                    _, src, cap = fig_lookup[ch_f]
                    target_blocks().append({
                        "type": "figure",
                        "num": fnum,
                        "src": f"assets/img/physics/{src}",
                        "caption": sanitize_runs(md_runs(cap)),
                    })
                # Skip the rest of this PDF caption block
                li += 1
                while li < len(lines):
                    l2 = lines[li]
                    t2 = " ".join(w.t for w in l2["ws"]).strip()
                    if (l2["top"] - lines[li - 1]["top"] > 34
                            or SEC_HEAD_RE.match(t2)
                            or WORKED_RE.match(t2)
                            or GRADED_HEAD_RE.match(t2)
                            or collapse_small_caps(t2).startswith(("INTUITION FIRST", "COMMON PITFALL", "FUNDAMENTAL LAW", "REAL-WORLD"))):
                        break
                    li += 1
                continue

            # Section headings (e.g. 1.1 ..., 52.1 ..., 63.3 ...)
            if first.bold and first.size >= 22:
                m_sec = SEC_HEAD_RE.match(alltext)
                if m_sec:
                    flush_pending()
                    title = m_sec.group(2).strip()
                    j = li + 1
                    while j < len(lines) and lines[j]["ws"] and lines[j]["ws"][0].bold and lines[j]["ws"][0].size >= 22 and lines[j]["top"] - lines[j - 1]["top"] < 46:
                        cont = " ".join(w.t for w in lines[j]["ws"]).strip()
                        if title.endswith(("-", "–")):
                            title = title[:-1] + cont
                        else:
                            title = title + " " + cont
                        j += 1
                    cur_sec = {"num": m_sec.group(1), "title": title, "blocks": []}
                    cur_ch["sections"].append(cur_sec)
                    li = j
                    continue

            # Appendix A chapter subheadings (e.g. "Chapter 1 Solutions (Mathematical Architecture)")
            if cur_ch["num"] == "A" and first.bold and first.size >= 22 and "Solutions" in alltext:
                flush_pending()
                title = alltext
                j = li + 1
                while j < len(lines) and lines[j]["ws"] and lines[j]["ws"][0].bold and lines[j]["ws"][0].size >= 22 and lines[j]["top"] - lines[j - 1]["top"] < 46:
                    cont = " ".join(w.t for w in lines[j]["ws"]).strip()
                    title = (title[:-1] + cont) if title.endswith("-") else (title + " " + cont)
                    j += 1
                sec_idx = len(cur_ch["sections"]) + 1
                cur_sec = {"num": f"A.{sec_idx}", "title": title, "blocks": []}
                cur_ch["sections"].append(cur_sec)
                li = j
                continue

            # Appendix B subheadings
            if cur_ch["num"] == "B" and first.bold and first.size >= 22:
                flush_pending()
                title = alltext
                j = li + 1
                while j < len(lines) and lines[j]["ws"] and lines[j]["ws"][0].bold and lines[j]["ws"][0].size >= 22 and lines[j]["top"] - lines[j - 1]["top"] < 46:
                    cont = " ".join(w.t for w in lines[j]["ws"]).strip()
                    title = (title[:-1] + cont) if title.endswith("-") else (title + " " + cont)
                    j += 1
                sec_idx = len(cur_ch["sections"]) + 1
                cur_sec = {"num": f"B.{sec_idx}", "title": title, "blocks": []}
                cur_ch["sections"].append(cur_sec)
                li = j
                continue

            # Graded Problem Set heading -> create dedicated section
            m_gp = GRADED_HEAD_RE.match(alltext)
            if m_gp and first.bold:
                flush_pending()
                gp_ch = int(m_gp.group(1))
                cur_sec = {"num": f"{gp_ch}.PS", "title": f"Graded Problem Set — Chapter {gp_ch}", "blocks": []}
                cur_ch["sections"].append(cur_sec)
                li += 1
                continue

            # Small-caps callout headings
            if collapsed.startswith("INTUITION FIRST"):
                flush_pending()
                # strip leading small-caps tokens
                cut = alltext.find("FIRST") + 5 if "FIRST" in alltext else alltext.find("IRST") + 4
                consumed = docbuild._words_upto(ws, cut)
                rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                pending = {"type": "intuition", "runs": rest, "indent": first.l, "last": ln["top"]}
                li += 1
                continue

            if collapsed.startswith("COMMON PITFALL ALERT"):
                flush_pending()
                cut = alltext.find("LERT") + 4 if "LERT" in alltext else len(alltext)
                consumed = docbuild._words_upto(ws, cut)
                rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                pending = {"type": "pitfall", "runs": rest, "indent": first.l, "last": ln["top"]}
                li += 1
                continue

            if collapsed.startswith("FUNDAMENTAL LAW"):
                flush_pending()
                # Gather title lines in navy bold (#1a355d)
                title_parts = [collapsed.split("—", 1)[-1].strip() if "—" in collapsed else "Fundamental Law"]
                j = li + 1
                while j < len(lines):
                    nxt_ws = lines[j]["ws"]
                    if not nxt_ws:
                        break
                    # Check if line starts bold small-caps continuation (left < 100 and bold)
                    if nxt_ws[0].bold and lines[j]["top"] - lines[j - 1]["top"] < 28 and len(" ".join(w.t for w in nxt_ws)) < 60:
                        t_nxt = collapse_small_caps(" ".join(w.t for w in nxt_ws).strip())
                        # Stop if it looks like body formula or paragraph
                        if any(c in t_nxt for c in ("=", "∇", "∂")) or not t_nxt[0].isupper():
                            break
                        title_parts.append(t_nxt)
                        j += 1
                    else:
                        break
                title = re.sub(r"\s+", " ", " ".join(title_parts)).strip(" :-—")
                pending = {"type": "law", "title": title.title() if title.isupper() else title, "runs": [], "indent": first.l, "last": ln["top"]}
                li = j
                continue

            if collapsed.startswith("REAL-WORLD"):
                flush_pending()
                title = collapsed.split("—", 1)[-1].strip() if "—" in collapsed else "Real-World & Research Application"
                pending = {"type": "application", "title": title.title() if title.isupper() else title, "runs": [], "indent": first.l, "last": ln["top"]}
                li += 1
                continue

            if collapsed.startswith("CHAPTER MASTERY SUMMARY"):
                flush_pending()
                cut = alltext.find("UMMARY") + 6 if "UMMARY" in alltext else len(alltext)
                consumed = docbuild._words_upto(ws, cut)
                rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                pending = {"type": "summary", "runs": rest, "indent": first.l, "last": ln["top"]}
                li += 1
                continue

            # Worked Example heading
            m_we = WORKED_RE.match(alltext)
            if m_we and first.bold:
                flush_pending()
                ex_num = m_we.group(1)
                title = m_we.group(2).strip()
                j = li + 1
                while j < len(lines) and lines[j]["ws"] and lines[j]["ws"][0].bold and lines[j]["top"] - lines[j - 1]["top"] < 30:
                    nxt = " ".join(w.t for w in lines[j]["ws"]).strip()
                    if LABEL_RE.match(nxt):
                        break
                    title = (title[:-1] + nxt) if title.endswith(("-", "–")) else (title + " " + nxt)
                    j += 1
                target_blocks().append({
                    "type": "example",
                    "num": ex_num,
                    "title": title,
                    "runs": [],
                })
                li = j
                continue

            # Problem: / Solution: labels
            m_lab = LABEL_RE.match(alltext)
            if m_lab and first.bold:
                flush_pending()
                kind = "question" if m_lab.group(1) == "Problem" else "solution"
                consumed = docbuild._words_upto(ws, alltext.find(":") + 1)
                rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                pending = {"type": kind, "label": m_lab.group(1), "runs": rest, "indent": first.l, "last": ln["top"]}
                li += 1
                continue

            # Graded Problem item inside a Graded Problem Set section (e.g. "1. [Basic] ...")
            if cur_sec and cur_sec["num"].endswith(".PS"):
                m_gi = GRADED_ITEM_RE.match(alltext)
                if m_gi:
                    flush_pending()
                    p_idx = m_gi.group(1)
                    tier = m_gi.group(2).strip("[]")
                    cut = m_gi.end(2)
                    consumed = docbuild._words_upto(ws, cut)
                    rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                    pending = {
                        "type": "problem",
                        "num": f"{cur_ch['num']}.{p_idx}",
                        "tier": tier,
                        "runs": rest,
                        "indent": first.l,
                        "last": ln["top"],
                    }
                    li += 1
                    continue

            # Appendix A solution item (e.g. "1.1 [Basic] ...")
            if cur_ch["num"] == "A":
                m_as = APP_SOL_ITEM_RE.match(alltext)
                if m_as and first.bold:
                    flush_pending()
                    s_num = m_as.group(1)
                    tier = m_as.group(2).strip("[]")
                    cut = m_as.end(2)
                    consumed = docbuild._words_upto(ws, cut)
                    rest = docbuild.merge_text_runs(docbuild.line_runs(ln, ws[consumed:]))
                    pending = {
                        "type": "app_sol",
                        "num": s_num,
                        "tier": tier,
                        "runs": rest,
                        "indent": first.l,
                        "last": ln["top"],
                    }
                    li += 1
                    continue

            # Compute runs for regular line
            runs = docbuild.merge_text_runs(docbuild.line_runs(ln))
            if not runs:
                li += 1
                continue

            # Display equation (never split a hyphenated prose continuation or sentence continuation)
            prev_hyphen = bool(pending and pending.get("runs") and pending["runs"][-1].get("k") == "text"
                               and str(pending["runs"][-1].get("v", "")).rstrip().endswith("-"))
            has_prose_words = any(r.get("k") == "text" and len(r.get("v", "").strip()) >= 4 for r in runs)
            if not prev_hyphen and not has_prose_words and docbuild.line_is_display(ln, runs):
                flush_pending()
                target_blocks().append({"type": "display", "runs": sanitize_runs(runs)})
                li += 1
                continue

            # Bullets
            if first.t.strip() == "•":
                flush_pending()
                rest = docbuild._strip_prefix(runs, "•")
                target_blocks().append({"type": "bullet", "runs": sanitize_runs(rest)})
                li += 1
                continue

            # Paragraph continuation vs new paragraph
            indent = first.l
            numbered = bool(re.match(r"^\d{1,2}\.\s", first.t))
            vgap = (ln["top"] - pending["last"]) if pending else 999
            page_wrapped = pending is not None and ln["top"] < 140 and pending["last"] > 720
            if (pending is not None
                    and not numbered
                    and (vgap < 36 or page_wrapped)
                    and (pending["type"] in ("intuition", "pitfall", "law", "application", "summary", "question", "solution", "problem", "app_sol")
                         or pending.get("glossaryTerm")
                         or indent >= pending["indent"] - 8)):
                pending["runs"] = docbuild.merge_text_runs(pending["runs"] + runs, dehyphenate=True)
                pending["last"] = ln["top"]
            else:
                flush_pending()
                pending = {"type": "para", "runs": runs, "indent": indent, "last": ln["top"]}
            li += 1

    flush_pending()
    return chapters


def nest_cards_and_attach_solutions(chapters):
    """Group Worked Examples & Graded Problems with their children and attach Appendix A solutions."""
    app_solutions = {}  # (book_ch, prob_idx_str) -> runs
    app_ch = next((c for c in chapters if c["num"] == "A"), None)
    if app_ch:
        for sec in app_ch["sections"]:
            for b in sec["blocks"]:
                if b["type"] == "app_sol":
                    parts = b["num"].split(".")
                    if len(parts) == 2:
                        ach = int(parts[0])
                        bch = APP_CH_TO_BOOK_CH.get(ach)
                        if bch:
                            app_solutions[(bch, parts[1])] = b["runs"]
                    b["type"] = "problem"
                    b["title"] = f"Solution {b['num']} [{b['tier']}]"
                    b["children"] = []

    def nest_block_list(raw, ch_num):
        out = []
        i = 0
        while i < len(raw):
            b = raw[i]
            if b["type"] == "example":
                card = {
                    "type": "example",
                    "num": b["num"],
                    "title": b["title"],
                    "runs": [],
                    "statement": [],
                    "children": [],
                }
                j = i + 1
                while j < len(raw) and raw[j]["type"] not in ("example", "problem", "figure", "table", "intuition", "pitfall", "law", "application", "summary"):
                    nxt = raw[j]
                    if nxt["type"] == "question":
                        card["statement"] = nxt["runs"]
                    elif nxt["type"] == "solution":
                        card["children"].append(nxt)
                    else:
                        card["children"].append(nxt)
                    j += 1
                out.append(card)
                i = j
                continue
            if b["type"] == "problem":
                pnum_parts = str(b.get("num", "")).split(".")
                p_idx = pnum_parts[1] if len(pnum_parts) == 2 else ""
                card = {
                    "type": "problem",
                    "num": b["num"],
                    "tier": b.get("tier", "Basic"),
                    "title": f"Problem {b['num']} · {b.get('tier', 'Basic')}",
                    "statement": b["runs"],
                    "runs": b["runs"],
                    "children": [],
                }
                sol_runs = app_solutions.get((ch_num, p_idx))
                if sol_runs:
                    card["children"].append({
                        "type": "solution",
                        "label": "Verified Solution (Appendix A)",
                        "runs": sol_runs,
                    })
                out.append(card)
                i += 1
                continue
            out.append(b)
            i += 1
        return out

    for ch in chapters:
        if ch["num"] in ("A", "B"):
            continue
        ch["intro"] = nest_block_list(ch.get("intro", []), ch["num"])
        for sec in ch["sections"]:
            sec["blocks"] = nest_block_list(sec["blocks"], ch["num"])

    return len(app_solutions)


def level_for_chapter(ch_num):
    if ch_num in ("A", "B"):
        return "Reference"
    if ch_num <= 6 or ch_num in (52, 58):
        return "Introductory"
    if ch_num <= 20 or ch_num in (53,):
        return "Undergraduate"
    if ch_num <= 32 or ch_num in (33, 34, 35, 36, 37, 38, 44, 45, 46, 48, 49, 54, 56, 57, 59):
        return "Graduate"
    if ch_num >= 60:
        return "Reference"
    return "PhD / Research"


def extract_ch61_glossary(chapters):
    """Extract clean A-Z entries from Chapter 61."""
    ch61 = next((c for c in chapters if c["num"] == 61), None)
    if not ch61:
        return []
    blocks = []
    for b in ch61.get("intro", []):
        blocks.append(b)
    for s in ch61.get("sections", []):
        blocks.extend(s.get("blocks", []))

    # Map keywords to primary chapters
    CH_HINTS = [
        ("Action", 7), ("Adiabatic", 7), ("AdS/CFT", 43), ("Aharonov", 20), ("Alfvén", 35),
        ("Anomaly", 42), ("Asymptotic", 31), ("BCS", 27), ("Bekenstein", 24), ("Bell", 22),
        ("Berry", 27), ("Bloch", 26), ("Bose", 11), ("Brewster", 15), ("Brillouin", 26),
        ("Carnot", 10), ("Casimir", 31), ("Chandrasekhar", 37), ("Chern", 27), ("Christoffel", 29),
        ("Color", 32), ("Coriolis", 2), ("Debye", 35), ("Dirac", 41), ("Doppler", 8),
        ("Effective", 42), ("Einstein", 29), ("Entropy", 11), ("Equivalence", 29), ("Ergosphere", 24),
        ("Fermi Energy", 11), ("Fermi’s", 20), ("Feynman", 20), ("Fluctuation", 12), ("Gauge", 32),
        ("Geodesic", 29), ("Goldstone", 32), ("Green", 1), ("Hamiltonian", 7), ("Hawking", 24),
        ("Heisenberg", 18), ("Higgs", 32), ("ISCO", 24), ("Ising", 12), ("Josephson", 27),
        ("Kerr", 24), ("Lagrangian", 7), ("Landau", 27), ("Larmor", 15), ("Liouville", 7),
        ("Lorentz", 17), ("Lyapunov", 9), ("Maxwell", 14), ("Meissner", 27), ("Navier", 9),
        ("Noether", 7), ("Partition", 11), ("Pauli", 19), ("Phonon", 26), ("Poisson", 7),
        ("Poynting", 14), ("Quantum Tunneling", 18), ("Rabi", 20), ("Renormalization", 12),
        ("Reynolds", 9), ("Riemann", 29), ("Schrödinger", 18), ("Schwarzschild", 29),
        ("Spin–Statistics", 31), ("Spontaneous", 32), ("Standard Model", 32), ("Virial", 37),
        ("WKB", 21), ("Yang–Mills", 32),
    ]

    entries = []
    for b in blocks:
        runs = b.get("runs") or []
        if not runs:
            continue
        term = b.get("glossaryTerm")
        if term or (runs[0].get("k") == "text" and runs[0].get("b")):
            if not term:
                term = runs[0]["v"].strip()
            rest = runs[1:]
            if rest and rest[0].get("k") == "text":
                rest = [dict(rest[0], v=rest[0]["v"].lstrip())] + rest[1:]
            ch_link = 1
            for kw, cnum in CH_HINTS:
                if term.lower().startswith(kw.lower()):
                    ch_link = cnum
                    break
            entries.append({
                "t": term,
                "ch": ch_link,
                "runs": sanitize_runs(rest),
            })
    return entries


def build_glossary_data(chapters):
    concepts = extract_ch61_glossary(chapters)

    formulas = []
    for tbl_key, default_ch in [("45.1", 45), ("45.2", 45)]:
        t = TABLES[tbl_key]
        part_label = "Parts I–IV · Classical, Thermal & EM" if tbl_key == "45.1" else "Parts V–VIII · Relativity, Quantum, GR & QFT"
        DOMAIN_CH = {
            "Newtonian Dynamics": 2, "Rotating Frames": 2, "Kepler Gravitation": 3,
            "Analytical Mechanics": 7, "Noether's Theorem": 7, "Waves & Acoustics": 8,
            "Fluid Dynamics": 9, "Thermodynamics": 10, "Stat Mech": 11,
            "Electrostatics & AC": 13, "Electrodynamics": 14, "Optics": 16,
            "Special Relativity": 17, "Covariant EM": 17, "Quantum Mechanics": 18,
            "QHO & Hydrogen": 19, "Advanced QM": 20, "Condensed Matter": 27,
            "Nuclear Physics": 28, "General Relativity": 29, "Black Hole Thermo": 24,
            "Cosmology": 30, "Quantum Field Theory": 31, "Standard Model": 32,
        }
        for row in t["rows"]:
            dom = row[0]
            tex = row[1].strip("$")
            meaning = row[2]
            formulas.append({
                "cat": part_label,
                "t": dom,
                "l": tex,
                "note": meaning,
                "ch": DOMAIN_CH.get(dom, default_ch),
            })

    # Add signature canonical formulas from specialized domains & mathematical methods
    extra_formulas = [
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Hooke Tensor & Lamé Elasticity", r"\sigma_{ij} = \lambda\varepsilon_{kk}\delta_{ij} + 2\mu\varepsilon_{ij},\quad v_P = \sqrt{\frac{\lambda + 2\mu}{\rho}}", "P-wave and S-wave speeds in elastic solids", 33),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Plasma Debye Length & Alfvén Speed", r"\lambda_D = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_0 e^2}},\quad v_A = \frac{B}{\sqrt{\mu_0 \rho}}", "Electrostatic plasma screening & MHD wave speed", 35),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Stellar Hydrostatic Equilibrium & Chandrasekhar", r"\frac{dP}{dr} = -\frac{GM(r)\rho(r)}{r^2},\quad M_{\mathrm{Ch}} \approx 1.44\,M_\odot", "Gravity vs. pressure balance in stars & white dwarfs", 37),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Kerr Horizon & Ergosphere", r"r_\pm = M \pm \sqrt{M^2 - a^2},\quad r_{\mathrm{ergo}}(\theta) = M + \sqrt{M^2 - a^2\cos^2\theta}", "Rotating black hole horizons in Boyer–Lindquist units", 24),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Lindblad Master Equation", r"\dot{\rho} = -\frac{i}{\hbar}[\hat{H}, \rho] + \sum_k \gamma_k\!\left(\hat{L}_k\rho\hat{L}_k^\dagger - \frac{1}{2}\{\hat{L}_k^\dagger\hat{L}_k, \rho\}\right)", "Markovian open-quantum-system decoherence", 50),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "BCS Superconducting Gap", r"\Delta(0) \approx 2\hbar\omega_D \exp\!\left(-\frac{1}{N(0)V}\right),\quad 2\Delta(0) = 3.53\,k_B T_c", "Universal weak-coupling superconductor energy gap", 27),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Bekenstein–Hawking & Hawking Temperature", r"S_{\mathrm{BH}} = \frac{k_B c^3 A}{4G\hbar},\quad T_H = \frac{\hbar c^3}{8\pi G M k_B}", "Quantum horizon thermodynamics", 24),
        ("Parts IX–X · Continuum, Plasma, Astro & Dirac", "Bell–CHSH Quantum Bound", r"|S_{\mathrm{CHSH}}| = |E(a,b) - E(a,b') + E(a',b) + E(a',b')| \leq 2\sqrt{2}", "Tsirelson's quantum bound beating classical limit 2", 22),
    ]
    for cat, t, l, note, ch in extra_formulas:
        formulas.append({"cat": cat, "t": t, "l": l, "note": note, "ch": ch})

    curvilinear = [
        {"name": "Cylindrical Coordinates $(\\rho, \\phi, z)$",
         "grad": r"\nabla f = \frac{\partial f}{\partial \rho}\hat{\boldsymbol{\rho}} + \frac{1}{\rho}\frac{\partial f}{\partial \phi}\hat{\boldsymbol{\phi}} + \frac{\partial f}{\partial z}\hat{\mathbf{z}}",
         "div": r"\nabla\cdot\mathbf{A} = \frac{1}{\rho}\frac{\partial(\rho A_\rho)}{\partial\rho} + \frac{1}{\rho}\frac{\partial A_\phi}{\partial\phi} + \frac{\partial A_z}{\partial z}",
         "lap": r"\nabla^2 f = \frac{1}{\rho}\frac{\partial}{\partial\rho}\!\left(\rho\frac{\partial f}{\partial\rho}\right) + \frac{1}{\rho^2}\frac{\partial^2 f}{\partial\phi^2} + \frac{\partial^2 f}{\partial z^2}"},
        {"name": "Spherical Coordinates $(r, \\theta, \\phi)$",
         "grad": r"\nabla f = \frac{\partial f}{\partial r}\hat{\mathbf{r}} + \frac{1}{r}\frac{\partial f}{\partial\theta}\hat{\boldsymbol{\theta}} + \frac{1}{r\sin\theta}\frac{\partial f}{\partial\phi}\hat{\boldsymbol{\phi}}",
         "div": r"\nabla\cdot\mathbf{A} = \frac{1}{r^2}\frac{\partial(r^2 A_r)}{\partial r} + \frac{1}{r\sin\theta}\frac{\partial(\sin\theta\,A_\theta)}{\partial\theta} + \frac{1}{r\sin\theta}\frac{\partial A_\phi}{\partial\phi}",
         "lap": r"\nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\phi^2}"},
    ]

    identities = [
        {"t": "BAC–CAB Vector Triple Product", "l": r"\mathbf{A}\times(\mathbf{B}\times\mathbf{C}) = \mathbf{B}(\mathbf{A}\cdot\mathbf{C}) - \mathbf{C}(\mathbf{A}\cdot\mathbf{B})"},
        {"t": "Curl of Curl", "l": r"\nabla\times(\nabla\times\mathbf{A}) = \nabla(\nabla\cdot\mathbf{A}) - \nabla^2\mathbf{A}"},
        {"t": "Divergence of Cross Product", "l": r"\nabla\cdot(\mathbf{A}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{A}) - \mathbf{A}\cdot(\nabla\times\mathbf{B})"},
        {"t": "Shifted Gaussian Integral", "l": r"\int_{-\infty}^{\infty} e^{-\alpha x^2 + \beta x}\,dx = \sqrt{\frac{\pi}{\alpha}}\exp\!\left(\frac{\beta^2}{4\alpha}\right)"},
    ]

    commandments = [
        ("Draw a Picture First", "Sketch coordinates, forces, field lines, ray paths, or spacetime diagrams before touching algebra."),
        ("Work Symbolically Until the Final Line", "Plugging in numbers early destroys dimensional checks, hides cancellations, and obscures scaling laws."),
        ("Check Dimensions at Every Step", "If you add a velocity to an acceleration, stop immediately—you dropped a factor of $t$."),
        ("Exploit Symmetry & Conservation Laws", "Before writing $\\mathbf{F} = m\\mathbf{a}$, ask: is energy, linear momentum, angular momentum, or charge conserved?"),
        ("Test Extreme Limiting Cases", "Set $\\theta \\to 0, 90^\\circ$, $m_1 \\gg m_2$, $v \\ll c$, or $\\hbar \\to 0$; your exact formula must collapse to the known classical limit."),
        ("Estimate Orders of Magnitude (Fermi Problems)", "Know whether an answer should be $10^{-10}\\text{ m}$ (atom), $10^{-15}\\text{ m}$ (nucleus), or $10^{11}\\text{ m}$ (AU)."),
        ("Use Small-Parameter Taylor Expansions", "Most exact solutions only exist perturbatively; master $(1+x)^\\alpha \\approx 1 + \\alpha x$ and $\\sin x \\approx x - x^3/6$."),
        ("Check Signs & Orientations Geometrically", "Does Lenz's law oppose the flux change? Does friction oppose impending slip?"),
        ("Audit Coordinate Singularities vs. Real Physics", "As at $r = 2M$ in Schwarzschild coordinates, test coordinate-invariant scalars (e.g. Kretschmann $R_{\\mu\\nu\\rho\\sigma}R^{\\mu\\nu\\rho\\sigma}$)."),
        ("Write Physical Explanations Alongside Algebra", "If you cannot explain why an equation holds in two plain-English sentences, you have not mastered it yet."),
    ]

    experiments = []
    for era, tbl_key in [("Classical, Thermal & EM (1589–1900)", "60.1"), ("Quantum, Nuclear, Relativistic & Frontier (1909–Present)", "60.2")]:
        for row in TABLES[tbl_key]["rows"]:
            experiments.append({
                "year": row[0],
                "name": row[1],
                "measurement": row[2],
                "impact": row[3],
                "era": era,
            })

    return {
        "concepts": concepts,
        "formulas": formulas,
        "constants": TABLES["B.1"]["rows"],
        "curvilinear": curvilinear,
        "identities": identities,
        "specialFunctions": TABLES["62.1"]["rows"],
        "greensFunctions": TABLES["62.2"]["rows"],
        "dimensionless": TABLES["62.3"]["rows"],
        "experiments": experiments,
        "roadmap": {
            "stages": TABLES["63.1"]["rows"],
            "commandments": commandments,
            "checklistParts": [
                {"part": p["roman"], "title": p["name"], "chapters": f"Ch. {p['chapters'][0]}–{p['chapters'][-1]}", "blurb": p["blurb"]}
                for p in PARTS
            ],
        },
    }


def main():
    ensure_inputs()
    outline = load_physics_outline()
    pages, _ = pdfxml.load(XML)
    print(f"Loaded {len(pages)} XML pages, {len(outline)} outline bookmarks")

    chapters = parse_pages_to_chapters(pages)
    n_app_attached = nest_cards_and_attach_solutions(chapters)

    # Enrich chapter metadata & clean titles from outline
    outline_chs = {}
    for t in outline:
        # Match chapter titles in outline against chapters in order
        pass
    for ch in chapters:
        ch["level"] = level_for_chapter(ch["num"])
        ch["title"] = re.sub(r"\s+", " ", ch["title"]).strip()
        if ch["num"] == "A":
            ch["title"] = "Appendix A: Complete Worked Solutions to All 144 Graded Problems"
        elif ch["num"] == "B":
            ch["title"] = "Appendix B: Master Reference — Physical Constants, Curvilinear Operators & Identities"
        # Extract chapter-level intuition box if present in intro
        intro_clean = []
        for b in ch.get("intro", []):
            if b["type"] == "intuition" and "intuitionBox" not in ch:
                ch["intuitionBox"] = b
            else:
                intro_clean.append(b)
        ch["intro"] = intro_clean

    # Count stats across intro + sections
    n_secs = sum(len(c["sections"]) for c in chapters)
    n_examples = 0
    n_problems = 0
    n_laws = 0
    n_pitfalls = 0
    n_figures = 0
    n_intuitions = 0
    for c in chapters:
        if c.get("intuitionBox"):
            n_intuitions += 1
        all_blocks = list(c.get("intro", [])) + [b for s in c["sections"] for b in s["blocks"]]
        for b in all_blocks:
            if b["type"] == "example":
                n_examples += 1
            elif b["type"] == "problem":
                n_problems += 1
            elif b["type"] == "law":
                n_laws += 1
            elif b["type"] == "pitfall":
                n_pitfalls += 1
            elif b["type"] == "figure":
                n_figures += 1
            elif b["type"] == "intuition":
                n_intuitions += 1

    print(f"Parsed {len(chapters)} chapters/appendices, {n_secs} sections, "
          f"{n_examples} examples, {n_problems} graded/appendix problems ({n_app_attached} Appendix A solutions attached), "
          f"{n_intuitions} intuition boxes, {n_laws} fundamental laws, {n_pitfalls} pitfall alerts, {n_figures} figures")

    treatise = {
        "meta": {
            "title": "The Complete Compendium of Physics",
            "subtitle": "From High-School Foundations to Quantum Field Theory, General Relativity & Modern Theoretical Research",
            "tagline": "Zero to Hero Edition · Self-Contained & Verified",
            "stats": {
                "chapters": len([c for c in chapters if isinstance(c["num"], int)]),
                "appendices": 2,
                "parts": len(PARTS),
                "sections": n_secs,
                "examples": n_examples,
                "problems": n_problems,
                "laws": n_laws,
                "pitfalls": n_pitfalls,
                "figures": n_figures,
                "pages": 407,
            },
            "source": "TheCompleteCompendiumofPhysicsZerotoHero.pdf",
        },
        "parts": PARTS,
        "figures": [
            {"num": num, "ch": ch, "src": f"assets/img/physics/{src}", "caption": sanitize_runs(md_runs(cap))}
            for ch, num, src, cap in FIGURES_META
        ],
        "chapters": chapters,
    }

    with open(OUT_TREATISE, "w", encoding="utf-8") as fh:
        fh.write("window.PHYSICS_TREATISE = ")
        json.dump(treatise, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    glossary = extract_data = build_glossary_data(chapters)
    with open(OUT_GLOSSARY, "w", encoding="utf-8") as fh:
        fh.write("window.PHYSICS_GLOSSARY = ")
        json.dump(glossary, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    # Build lightweight cross-subject PORTAL_INDEX for instant search on index.html
    portal_entries = []
    # 1. Load Math treatise chapters/sections if present
    math_path = os.path.join(ROOT, "assets", "data", "treatise.js")
    if os.path.exists(math_path):
        raw_m = open(math_path, encoding="utf-8").read()
        raw_m = re.sub(r"^window\.TREATISE\s*=\s*", "", raw_m).rstrip(";\n ")
        mt = json.loads(raw_m)
        for ch in mt.get("chapters", []):
            portal_entries.append({
                "subj": "Math",
                "title": ch["title"],
                "kicker": f"Math Ch. {ch['num']}",
                "ctx": f"Volume {ch.get('volume', '')}",
                "body": " ".join(s["title"] for s in ch.get("sections", [])),
                "href": f"reader.html#ch{ch['num']}",
            })
            for sec in ch.get("sections", []):
                portal_entries.append({
                    "subj": "Math",
                    "title": sec["title"],
                    "kicker": f"Math §{sec['num']}",
                    "ctx": f"Ch. {ch['num']}",
                    "body": ch["title"],
                    "href": f"reader.html#ch{ch['num']}-{sec['num'].replace('.', '-')}",
                })

    # 2. Physics chapters, sections, figures & glossary concepts
    for ch in chapters:
        ch_id = ch["num"]
        portal_entries.append({
            "subj": "Physics",
            "title": ch["title"],
            "kicker": f"Physics Ch. {ch_id}" if isinstance(ch_id, int) else f"Physics Appendix {ch_id}",
            "ctx": f"Part {PARTS[ch['part'] - 1]['roman']} · {ch['level']}",
            "body": " ".join(s["title"] for s in ch.get("sections", [])),
            "href": f"physics-reader.html#ch{ch_id}",
        })
        for sec in ch.get("sections", []):
            portal_entries.append({
                "subj": "Physics",
                "title": sec["title"],
                "kicker": f"Physics §{sec['num']}",
                "ctx": f"Ch. {ch_id}",
                "body": ch["title"],
                "href": f"physics-reader.html#ch{ch_id}-{str(sec['num']).replace('.', '-')}",
            })
    for c in glossary["concepts"]:
        portal_entries.append({
            "subj": "Physics",
            "title": c["t"],
            "kicker": "Physics Concept",
            "ctx": f"Ch. {c['ch']}",
            "body": " ".join(r.get("v", "") or r.get("latex", "") for r in c["runs"]),
            "href": f"physics-glossary.html",
        })

    # 3. Interactive Labs (16 total)
    labs = [
        ("Math Lab", "Symbolic Function Plotter", "Calculus derivatives, tangent lines, signed area", "lab.html#plot"),
        ("Math Lab", "Riemann & Simpson Quadrature", "Numerical integration convergence", "lab.html#riemann"),
        ("Math Lab", "Gradient Descent Optimizer Race", "SGD vs Momentum vs Adam on non-convex surfaces", "lab.html#descent"),
        ("Math Lab", "Black–Scholes Option Pricer & Greeks", "Delta, Gamma, Vega, Theta, Implied Volatility", "lab.html#option"),
        ("Math Lab", "Probability & Central Limit Theorem", "Sampling distribution convergence", "lab.html#prob"),
        ("Math Lab", "Linear Algebra & 2×2 SVD", "Eigenvalues, singular values, unit circle deformation", "lab.html#linalg"),
        ("Math Lab", "Fourier Epicycles & Harmonics", "Square/sawtooth synthesis and rotating phasors", "lab.html#fourier"),
        ("Math Lab", "Stochastic GBM Monte Carlo", "Geometric Brownian Motion price paths", "lab.html#gbm"),
        ("Physics Lab", "Projectile Motion & Aerodynamic Drag", "Vacuum vs quadratic drag energy dissipation", "physics-lab.html#projectile"),
        ("Physics Lab", "Kepler & General Relativistic Orbits", "Conic sections, effective potential & Schwarzschild precession", "physics-lab.html#orbits"),
        ("Physics Lab", "Driven Damped Oscillator & RLC Resonance", "Phase portrait, Q-factor and frequency response", "physics-lab.html#oscillator"),
        ("Physics Lab", "Wave Optics: Double-Slit & Grating", "Spectral wavelength fringes & Fraunhofer envelope", "physics-lab.html#optics"),
        ("Physics Lab", "Electrostatic Field Lines & Equipotentials", "Interactive multi-charge E-field and potential solver", "physics-lab.html#fields"),
        ("Physics Lab", "Special Relativity & Minkowski Spacetime", "Boosted axes, light cones, time dilation & gamma", "physics-lab.html#relativity"),
        ("Physics Lab", "Quantum Mechanics Explorer", "Harmonic oscillator, barrier tunneling & Hydrogen orbitals", "physics-lab.html#quantum"),
        ("Physics Lab", "Thermodynamics & Quantum Gases", "Maxwell–Boltzmann speeds, Carnot PV cycle & FD/BE stats", "physics-lab.html#thermo"),
    ]
    for subj, title, body, href in labs:
        portal_entries.append({
            "subj": "Lab",
            "title": title,
            "kicker": subj,
            "ctx": "Interactive Instrument",
            "body": body,
            "href": href,
        })

    with open(OUT_PORTAL, "w", encoding="utf-8") as fh:
        fh.write("window.PORTAL_INDEX = ")
        json.dump({"entries": portal_entries}, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    print(f"Wrote {OUT_TREATISE} ({os.path.getsize(OUT_TREATISE) // 1024} KB)")
    print(f"Wrote {OUT_GLOSSARY} ({os.path.getsize(OUT_GLOSSARY) // 1024} KB)")
    print(f"Wrote {OUT_PORTAL} ({os.path.getsize(OUT_PORTAL) // 1024} KB)")


if __name__ == "__main__":
    main()
