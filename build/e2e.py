#!/usr/bin/env python3
"""Comprehensive end-to-end test suite for the MATHEMATICA site (all 5 pages)."""
import http.server
import socketserver
import threading
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORT = 8745
SUPPORT_URL = "https://www.buymeachai.in/pratyush"
fails = []


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, *a):
        pass


socketserver.ThreadingTCPServer.allow_reuse_address = True
httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()


def check(name, cond, detail=""):
    print(("  PASS  " if cond else "  FAIL  ") + name + ("" if cond else "  — " + str(detail)))
    if not cond:
        fails.append(name)


def check_support(pg, label, minimum=1):
    links = pg.query_selector_all(f'a[href="{SUPPORT_URL}"]')
    check(f"{label}: support link present", len(links) >= minimum, len(links))
    safe = all((l.get_attribute("target") == "_blank" and
                l.get_attribute("rel") == "noopener noreferrer") for l in links)
    check(f"{label}: support link opens safely", bool(links) and safe)
    check(f"{label}: support band visible", pg.is_visible(".support-band"))


with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])
    errors = []

    # ------------------------------------------------- 0. PORTAL 3D HOME
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errors.append(("pageerror", str(e))))
    pg.on("console", lambda m: errors.append(("console", m.text))
          if m.type == "error" else None)

    shots_dir = "/tmp/verify_shots"
    os.makedirs(shots_dir, exist_ok=True)

    pg.goto(f"http://127.0.0.1:{PORT}/index.html", wait_until="networkidle")
    pg.wait_for_timeout(1200)
    check("portal: title includes Education Should Be Free", "Education Should Be Free" in pg.title(), pg.title())
    check("portal: 3D canvas mounted with non-zero size",
          pg.evaluate("(() => { const c = document.getElementById('portalCanvas'); return c && c.width > 200 && c.height > 200; })()"))
    for pm in ["math", "relativity", "quantum", "chaos", "orrery"]:
        pg.click(f'.portal-mode-btn[data-portal-mode="{pm}"]')
        pg.wait_for_timeout(220)
        check(f"portal: 3D mode switches to {pm}",
              "on" in (pg.get_attribute(f'.portal-mode-btn[data-portal-mode="{pm}"]', "class") or ""))
    check("portal: both flagship subject cards visible",
          pg.is_visible(".subject-card.is-math") and pg.is_visible(".subject-card.is-phys"))
    check("portal: 6 upcoming subject cards rendered",
          len(pg.query_selector_all(".upcoming-card")) == 6)
    check("portal: 8 featured lab cards rendered",
          len(pg.query_selector_all(".portal-lab-card")) == 8)
    check("portal: 8 featured plates rendered & loaded",
          len(pg.query_selector_all("#portalPlatesGrid .plate-card")) == 8 and
          not pg.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)"))
    pg.screenshot(path=f"{shots_dir}/portal-light.png")

    # Cross-subject search on portal
    pg.keyboard.press("/")
    pg.wait_for_timeout(300)
    pg.fill("#searchInput", "Schrödinger")
    pg.wait_for_timeout(350)
    check("portal search: finds Physics Schrödinger results",
          len(pg.query_selector_all(".sr")) > 0 and
          "physics" in pg.inner_text("#searchResults").lower())
    pg.fill("#searchInput", "Galois")
    pg.wait_for_timeout(350)
    check("portal search: finds Math Galois results",
          len(pg.query_selector_all(".sr")) > 0 and
          "math" in pg.inner_text("#searchResults").lower())
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(200)

    pg.click("[data-theme-toggle]")
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{shots_dir}/portal-dark.png")
    pg.click("[data-theme-toggle]")
    pg.wait_for_timeout(250)

    # ------------------------------------------------------------ mathematics landing
    pg.goto(f"http://127.0.0.1:{PORT}/mathematics.html", wait_until="networkidle")
    pg.wait_for_timeout(1000)

    check("landing: hero title", "MATHEMATICA" in pg.title(), pg.title())
    check("landing: default theme is Archival Paper (light)",
          pg.get_attribute("html", "data-theme") == "light")
    check("landing: stats rendered", len(pg.query_selector_all("#statStrip .stat")) == 6)
    check("landing: volume cards (5 volumes)", len(pg.query_selector_all(".vol")) == 5)
    check("landing: chapter cards (36 chapters)", len(pg.query_selector_all(".ch-card")) == 36)
    check("landing: Download PDF Book button present & downloadable",
          pg.is_visible("#heroPdfBtn") and
          pg.request.get(f"http://127.0.0.1:{PORT}/assets/pdf/TheUnabridgedEncyclopediaofMathematics.pdf").body()[:5] == b"%PDF-")
    check("landing: feature ledger cells", len(pg.query_selector_all(".feat")) >= 6)
    check("landing: visual plates gallery loaded",
          len(pg.query_selector_all("#platesGrid .plate-card")) >= 6)
    broken_imgs = pg.evaluate(
        "[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
    check("landing: all plate images loaded cleanly", not broken_imgs, broken_imgs)
    # Expand all 17 visual plates & open lightbox
    pg.click("#togglePlates")
    pg.wait_for_timeout(300)
    check("landing: expands all 17 visual plates",
          len(pg.query_selector_all("#platesGrid .plate-card")) == 17)
    pg.click("#platesGrid [data-plate-zoom]")
    pg.wait_for_timeout(250)
    check("landing: figure lightbox opens", pg.is_visible(".lightbox.open"))
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(200)
    check("landing: figure lightbox closes on escape", not pg.is_visible(".lightbox.open"))

    # Interactive hero plate switches specimens
    for plate in ["roots", "svd", "gbm", "fourier"]:
        pg.click(f'.plate-tab[data-plate="{plate}"]')
        pg.wait_for_timeout(150)
        check(f"landing: hero plate switches to {plate}",
              "on" in (pg.get_attribute(f'.plate-tab[data-plate="{plate}"]', "class") or ""))

    check_support(pg, "landing", 2)
    check("landing: hero support link", pg.is_visible(".hero-support"))
    check("landing: no fake footer links",
          len(pg.query_selector_all('.foot-grid a[href="#"]')) == 0)
    check("landing: colophon rendered",
          len(pg.query_selector_all(".foot-note")) >= 3)
    internal = set(pg.eval_on_selector_all(
        'a[href$=".html"]', "els => els.map(e => e.getAttribute('href'))"))
    broken = [h for h in sorted(internal)
              if not pg.request.get(f"http://127.0.0.1:{PORT}/{h.lstrip('/')}").ok]
    check("landing: every internal page link resolves", not broken, broken)
    check("landing: math rendered in feature ledger",
          len(pg.query_selector_all(".fmath .katex")) >= 4)

    # Filter by volume
    pg.click('.chip[data-vol="4"]')
    pg.wait_for_timeout(250)
    check("landing: volume filter (Vol IV = 12 chapters)",
          len(pg.query_selector_all(".ch-card")) == 12)
    pg.click('.chip[data-vol="5"]')
    pg.wait_for_timeout(250)
    check("landing: volume filter (Vol V = 13 chapters)",
          len(pg.query_selector_all(".ch-card")) == 13)

    # Theme toggle light -> dark -> light
    pg.click("[data-theme-toggle]")
    pg.wait_for_timeout(250)
    check("landing: theme toggles to dark (Obsidian Atelier)",
          pg.get_attribute("html", "data-theme") == "dark")
    pg.click("[data-theme-toggle]")
    pg.wait_for_timeout(200)
    check("landing: theme toggles back to light",
          pg.get_attribute("html", "data-theme") == "light")

    # ------------------------------------------------------------- search
    pg.keyboard.press("/")
    pg.wait_for_timeout(350)
    check("search: modal opens", pg.is_visible("#searchModal"))
    pg.fill("#searchInput", "Cayley-Hamilton")
    pg.wait_for_timeout(500)
    check("search: results for Cayley-Hamilton",
          len(pg.query_selector_all(".sr")) > 0)
    pg.fill("#searchInput", "Black-Scholes PDE")
    pg.wait_for_timeout(500)
    check("search: results for Black-Scholes PDE",
          len(pg.query_selector_all(".sr")) > 0)
    pg.fill("#searchInput", "engineering students")
    pg.wait_for_timeout(450)
    check("search: result labelled by card",
          "worked example" in pg.inner_text("#searchResults .sr-kind").lower(),
          pg.inner_text("#searchResults .sr-kind"))
    pg.fill("#searchInput", "3Blue1Brown")
    pg.wait_for_timeout(450)
    check("search: indexes Part II Video Curriculum",
          len(pg.query_selector_all(".sr")) > 0)
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(250)
    check("search: closes on escape", not pg.is_visible("#searchModal"))

    # Chapter 0 Foundations + Ch 1 Pedagogy blocks
    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch0", wait_until="networkidle")
    pg.wait_for_timeout(800)
    check("reader: Ch 0 Absolute Foundations loads via #ch0",
          "Absolute Foundations" in pg.inner_text(".ch-head h1") and
          pg.is_visible(".ped-intuition") and pg.is_visible(".ped-walk") and pg.is_visible(".ped-pitfall"))

    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch1", wait_until="networkidle")
    pg.wait_for_timeout(1100)
    check("reader: chapter heading", len(pg.query_selector_all(".ch-head h1")) == 1)
    check("reader: Ch 1 Motivation Box rendered",
          pg.is_visible(".ch-intro-box") and "Bedrock" in pg.inner_text(".ch-intro-box"))
    check("reader: Ch 1 §1.1 inline intuition + walkthrough + pitfall rendered",
          pg.is_visible(".ped-intuition") and pg.is_visible(".ped-walk") and pg.is_visible(".ped-pitfall"))
    check("reader: inline math baseline bug fixed (no inline-block mx-wide floating)",
          pg.evaluate("""() => [...document.querySelectorAll('#ch1-1-1 + .sec-body .mx')]
              .every(el => getComputedStyle(el).display === 'inline' || getComputedStyle(el).display === 'block')"""))
    check_support(pg, "reader", 1)
    check("reader: treatise has 146 sections",
          pg.evaluate("window.TREATISE.meta.stats.sections") == 146)
    check("reader: 855 worked solutions",
          pg.evaluate("window.TREATISE.meta.stats.examples + window.TREATISE.meta.stats.problems") == 855)
    check("reader: 17 figures in treatise metadata",
          pg.evaluate("window.TREATISE.meta.stats.figures") == 17)
    check("reader: toc entries", len(pg.query_selector_all(".toc a")) > 100)
    check("reader: katex spans", len(pg.query_selector_all(".katex")) > 30)
    check("reader: section headings", len(pg.query_selector_all(".sec-head")) >= 4)
    check("reader: theorem card", len(pg.query_selector_all(".tcard.theorem")) >= 1)
    check("reader: Ch 1 tier dividers restored",
          len(pg.query_selector_all(".tier")) >= 3)
    check("reader: paired video strip present",
          pg.is_visible(".ch-videos-strip"))

    # Chapter filter bar (Examples / All)
    pg.click('[data-ch-filter="example"]')
    pg.wait_for_timeout(250)
    vis_ex = len(pg.query_selector_all(".tcard.ex:not(.hide)"))
    vis_pr = len(pg.query_selector_all(".tcard.prob:not(.hide)"))
    check("reader: chapter filter isolates examples", vis_ex == 6 and vis_pr == 0, (vis_ex, vis_pr))
    pg.click('[data-ch-filter="all"]')
    pg.wait_for_timeout(200)

    # Chapter 14: Symbol Decoder + Figure 5 + Clean Theorem 14.1 + Tier 4
    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch14", wait_until="networkidle")
    pg.wait_for_timeout(1100)
    check("reader: Ch 14 Symbol Decoder table rendered",
          pg.is_visible(".sym-table") and len(pg.query_selector_all(".sym-table tbody tr")) == 4)
    check("reader: Ch 14 Figure 5 rendered & loaded",
          pg.evaluate("document.querySelector('.fig-plate img')?.naturalWidth > 1000"))
    check("reader: Ch 14 Theorem 14.1 clean & Tier 4 restored",
          "Eckart" in pg.inner_text(".tcard.theorem") and
          any("Tier 4" in el.inner_text() for el in pg.query_selector_all(".tier")))

    # Chapter 22: Master Rosetta Stone + 30 Folded Final Exam cards
    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch22", wait_until="networkidle")
    pg.wait_for_timeout(1100)
    heads = pg.eval_on_selector_all(
        ".sec-head h2", "els => els.map(e => e.textContent.trim())")
    check("reader: chapter 22 has Master Rosetta Stone table",
          "rosetta stone" in pg.inner_text(".sym-table-wrap").lower())
    check("reader: chapter 22 has exactly two sections", len(heads) == 2, heads)
    check("reader: chapter 22 section numbers",
          all(h.startswith(p) for h, p in zip(heads, ["22.1", "22.2"])), heads)
    check("reader: chapter 22 part B is 20 problems",
          "20 Advanced" in heads[1] and "22.30" in heads[1], heads)
    exam_cards = pg.query_selector_all(".tcard.exam")
    check("reader: chapter 22 has 30 exam cards", len(exam_cards) == 30, len(exam_cards))
    all_folded = all("open" not in (c.get_attribute("class") or "") and
                     c.query_selector(".tcard-toggle") is not None for c in exam_cards)
    check("reader: all 30 exam solutions start collapsed with toggle", all_folded)
    exam_cards[0].query_selector(".tcard-toggle").click()
    pg.wait_for_timeout(250)
    check("reader: exam 22.1 solution reveals on click",
          exam_cards[0].query_selector(".tcard-solution").is_visible())

    # Volume V checks: Ch. 25 (Fig 13), Ch. 27 (Fig 14), Ch. 28 (Fig 15), Ch. 30 (Fig 16), Ch. 35 (Fig 17 + Turing/Gödel/Chaos)
    for ch_n, fig_label, kw in [
        (25, "Figure 13", "Euler"),
        (27, "Figure 14", "Residue"),
        (28, "Figure 15", "Stokes"),
        (30, "Figure 16", "Kalman"),
        (35, "Figure 17", "Halting"),
    ]:
        pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch{ch_n}", wait_until="networkidle")
        pg.wait_for_timeout(700)
        check(f"reader: Vol V Ch. {ch_n} loads {fig_label} & theorem",
              "VOLUME V" in pg.inner_text(".ch-head .vol-pill").upper() and
              pg.evaluate("document.querySelector('.fig-plate img')?.naturalWidth > 1000") and
              kw in pg.inner_text(".tcard.theorem"))

    # Encyclopedia Ch. 31-34 spot check (Logic, Variations, Causality, Category Theory/Yoneda)
    for ch_n, kw in [(31, "Cantor"), (32, "Euler"), (33, "Cramér"), (34, "Brouwer")]:
        pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch{ch_n}", wait_until="networkidle")
        pg.wait_for_timeout(600)
        check(f"reader: Encyclopedia Ch. {ch_n} loads theorem ({kw})",
              kw in pg.inner_text(".tcard.theorem") and pg.is_visible(".ped-intuition"))

    # Next / Prev + Expand All + Mark Read
    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch17", wait_until="networkidle")
    pg.wait_for_timeout(900)
    pg.click("#nextCh")
    pg.wait_for_timeout(700)
    check("reader: next chapter", "18" in pg.inner_text(".ch-head .vol-pill"))
    pg.click("#toggleAll")
    pg.wait_for_timeout(400)
    check("reader: expand all", len(pg.query_selector_all(".tcard.open")) > 5)
    check("reader: rail items", len(pg.query_selector_all("#railList a")) >= 3)
    pg.click("#markRead")
    pg.wait_for_timeout(200)
    check("reader: mark read", "✓" in pg.inner_text("#markRead"))

    # --------------------------------------------------------------- lab (8 instruments)
    pg.goto(f"http://127.0.0.1:{PORT}/lab.html", wait_until="networkidle")
    pg.wait_for_timeout(1000)
    check("lab: plotter canvas", pg.query_selector("#pCanvas") is not None)
    check("lab: readout populated", "f(x" in pg.inner_text("#pReadout"))
    check_support(pg, "lab", 1)
    # Regression test: Signed Area toggle must NOT throw ReferenceError
    pg.click('[data-pane="plot"] [data-tg="area"]')
    pg.wait_for_timeout(250)
    check("lab: signed area toggle works without error",
          "on" in (pg.get_attribute('[data-pane="plot"] [data-tg="area"]', "class") or ""))

    for t in ["riemann", "descent", "option", "prob", "linalg", "fourier", "gbm"]:
        pg.click(f'.tab[data-tab="{t}"]')
        pg.wait_for_timeout(450)
        check(f"lab: {t} pane visible", pg.is_visible(f'.tabpane[data-pane="{t}"]'))
    check("lab: GBM Monte Carlo vs Black-Scholes readout populated",
          "Black–Scholes" in pg.inner_text("#gReadout"))

    # Expression parser check
    pg.click('.tab[data-tab="plot"]')
    pg.wait_for_timeout(350)
    pg.fill("#pFn", "x^2 - 4")
    pg.wait_for_timeout(500)
    check("lab: expression parser",
          "2 · x" in pg.inner_text("#pReadout") or "2x" in pg.inner_text("#pReadout"),
          pg.inner_text("#pReadout")[:80])

    # ----------------------------------------------------------- curriculum
    pg.goto(f"http://127.0.0.1:{PORT}/curriculum.html", wait_until="networkidle")
    pg.wait_for_timeout(800)
    check_support(pg, "curriculum", 1)
    check("curriculum: 7 progressive stages rendered",
          len(pg.query_selector_all("#currStages .stage-block")) == 7)
    check("curriculum: 50 subtopics rendered",
          len(pg.query_selector_all(".sub-row")) == 50)
    vid_links = pg.query_selector_all(".vid-link")
    check("curriculum: 149 direct YouTube watch links",
          len(vid_links) == 149, len(vid_links))
    all_yt = all("youtube.com/watch?v=" in (v.get_attribute("href") or "") for v in vid_links)
    check("curriculum: every video link is an exact youtube.com/watch URL", all_yt)
    check("curriculum: Stage 8 Cross-Domain Synthesis table rendered",
          len(pg.query_selector_all(".synth-table tbody tr")) == 6)
    # Mark first subtopic completed and verify progress bar updates
    pg.click('.sub-check[data-check="1.1"]')
    pg.wait_for_timeout(200)
    check("curriculum: mastery checkbox persists progress",
          "1 / 50" in pg.inner_text("#currProgress"))
    pg.click('.sub-check[data-check="1.1"]')

    # ----------------------------------------------------------- glossary
    pg.goto(f"http://127.0.0.1:{PORT}/glossary.html", wait_until="networkidle")
    pg.wait_for_timeout(800)
    check_support(pg, "glossary", 1)
    check("glossary: 134 concepts rendered",
          len(pg.query_selector_all("#gTerms .g-entry")) == 134)
    check("glossary: KaTeX rendered inside concept definitions",
          len(pg.query_selector_all("#gTerms .katex")) > 180)
    pg.click('.chip[data-mode="formulas"]')
    pg.wait_for_timeout(450)
    check("glossary: 70 formulas rendered in KaTeX",
          len(pg.query_selector_all("#gFormulas .formula-card")) == 70 and
          len(pg.query_selector_all("#gFormulas .katex")) >= 70)
    pg.click('.chip[data-mode="theorems"]')
    pg.wait_for_timeout(450)
    check("glossary: 44 theorem index rows",
          len(pg.query_selector_all("#gTheorems .g-theorem")) == 44)
    pg.click('.chip[data-mode="terms"]')
    pg.wait_for_timeout(250)
    before_filter = len(pg.query_selector_all("#gTerms .g-entry"))
    pg.fill("#gSearch", "Black")
    pg.wait_for_timeout(350)
    after_filter = len(pg.query_selector_all("#gTerms .g-entry"))
    check("glossary: filter works", 0 < after_filter < before_filter,
          f"{after_filter} of {before_filter}")

    # --------------------------------------------------- PHYSICS SUITE (4 pages)
    pg.goto(f"http://127.0.0.1:{PORT}/physics.html", wait_until="networkidle")
    pg.wait_for_timeout(1000)
    check("physics: page title", "PHYSICA" in pg.title(), pg.title())
    check("physics: 6 stat strip items", len(pg.query_selector_all("#physStatStrip .stat")) == 6)
    check("physics: 16 part cards", len(pg.query_selector_all("#partsGrid .part-card")) == 16)
    check("physics: 65 chapter/appendix cards", len(pg.query_selector_all("#physChapterGrid .ch-card")) == 65)
    check("physics: 407p PDF downloadable",
          pg.is_visible("#physHeroPdfBtn") and
          pg.request.get(f"http://127.0.0.1:{PORT}/assets/pdf/TheCompleteCompendiumofPhysicsZerotoHero.pdf").body()[:5] == b"%PDF-")
    for ptab in ["optics", "quantum", "spacetime", "kepler"]:
        pg.click(f'[data-phys-plate="{ptab}"]')
        pg.wait_for_timeout(120)
        check(f"physics: specimen plate switches to {ptab}",
              "on" in (pg.get_attribute(f'[data-phys-plate="{ptab}"]', "class") or ""))
    pg.click("#physTogglePlates")
    pg.wait_for_timeout(500)
    check("physics: expands all 32 scientific plates",
          len(pg.query_selector_all("#physPlatesGrid .plate-card")) == 32)
    broken_phys = pg.evaluate(
        "[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
    check("physics: all 32 plate images loaded cleanly", not broken_phys, broken_phys)
    pg.click("#physPlatesGrid [data-phys-zoom]")
    pg.wait_for_timeout(250)
    check("physics: plate lightbox opens", pg.is_visible(".lightbox.open"))
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(200)
    pg.screenshot(path=f"{shots_dir}/physics-landing.png")

    # Physics Reader spot checks across Ch 1, 18, 24, 45, 60, App A, App B
    for pch, kw in [
        ("1", "Mathematical Architecture"),
        ("18", "Foundations of Quantum"),
        ("24", "Kerr"),
        ("45", "Master Formula"),
        ("60", "Landmark Experiments"),
        ("A", "Appendix A"),
        ("B", "Appendix B"),
    ]:
        pg.goto(f"http://127.0.0.1:{PORT}/physics-reader.html#ch{pch}", wait_until="networkidle")
        pg.wait_for_timeout(600)
        check(f"physics-reader: #ch{pch} renders ({kw})",
              kw.lower() in pg.inner_text("#physContent").lower() and
              pg.evaluate("document.querySelectorAll('.katex-error').length") == 0)

    pg.goto(f"http://127.0.0.1:{PORT}/physics-reader.html#ch1", wait_until="networkidle")
    pg.wait_for_timeout(700)
    check("physics-reader: Ch 1 has Intuition, Fundamental Law, Fig 1.1 & Graded Problems",
          pg.is_visible(".ped-intuition") and pg.is_visible(".ped-law") and
          pg.evaluate("document.querySelector('.fig-plate img')?.naturalWidth > 1000") and
          len(pg.query_selector_all(".tcard.prob")) == 6)
    # Open first Graded Problem's Appendix A solution
    pg.click(".tcard.prob .tcard-toggle")
    pg.wait_for_timeout(200)
    check("physics-reader: Appendix A solution reveals on click",
          pg.is_visible(".tcard.prob .tcard-solution"))
    pg.screenshot(path=f"{shots_dir}/physics-reader.png")

    # Physics Lab (all 8 instruments)
    pg.goto(f"http://127.0.0.1:{PORT}/physics-lab.html", wait_until="networkidle")
    pg.wait_for_timeout(600)
    for t in ["projectile", "orbits", "oscillator", "optics", "fields", "relativity", "quantum", "thermo"]:
        pg.click(f'#physLabTabs .tab[data-tab="{t}"]')
        pg.wait_for_timeout(300)
        check(f"physics-lab: {t} pane visible", pg.is_visible(f'.tabpane[data-pane="{t}"]'))
    pg.click('#physLabTabs .tab[data-tab="orbits"]')
    pg.wait_for_timeout(350)
    pg.screenshot(path=f"{shots_dir}/physics-lab.png")

    # Physics Reference Atlas (5 modes)
    pg.goto(f"http://127.0.0.1:{PORT}/physics-glossary.html", wait_until="networkidle")
    pg.wait_for_timeout(600)
    check("physics-glossary: concepts rendered", len(pg.query_selector_all("#pgConcepts .g-entry")) >= 50)
    for pm, sel in [
        ("formulas", "#pgFormulas .formula-card"),
        ("constants", "#pgConstants .phys-table tbody tr"),
        ("experiments", "#pgExperiments .timeline-card"),
        ("roadmap", "#pgRoadmap .mastery-item"),
    ]:
        pg.click(f'[data-pg-mode="{pm}"]')
        pg.wait_for_timeout(350)
        check(f"physics-glossary: {pm} mode rendered", len(pg.query_selector_all(sel)) >= 15)

    # --------------------------------------------------- mobile (all 10 pages)
    mobile = b.new_page(viewport={"width": 390, "height": 844})
    mobile.on("pageerror", lambda e: errors.append(("mobile", str(e))))
    mobile.goto(f"http://127.0.0.1:{PORT}/reader.html#ch14", wait_until="networkidle")
    mobile.wait_for_timeout(700)
    check("mobile: reader ch14 zero horizontal overflow",
          mobile.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth") == 0)
    check("mobile: statements visible while collapsed",
          mobile.evaluate("""() => [...document.querySelectorAll('.tcard-statement')]
              .every(el => el.getBoundingClientRect().height > 0)"""))
    check("mobile: toc hidden initially",
          mobile.get_attribute("#toc", "aria-hidden") == "true")
    mobile.click("#tocToggle")
    mobile.wait_for_timeout(250)
    check("mobile: toc opens", mobile.get_attribute("#toc", "aria-hidden") == "false")
    check("mobile: expand-all available in toc", mobile.is_visible("#tocExpand"))
    mobile.click("#tocExpand")
    mobile.wait_for_timeout(350)
    check("mobile: expand all from toc",
          len(mobile.query_selector_all(".tcard.open")) > 5)
    mobile.keyboard.press("Escape")
    mobile.wait_for_timeout(200)
    check("mobile: toc closes on escape",
          mobile.get_attribute("#toc", "aria-hidden") == "true")
    for path in ["index", "mathematics", "lab", "curriculum", "glossary",
                 "physics", "physics-reader", "physics-lab", "physics-glossary"]:
        mobile.goto(f"http://127.0.0.1:{PORT}/{path}.html", wait_until="networkidle")
        mobile.wait_for_timeout(550)
        check(f"mobile: {path} zero horizontal overflow",
              mobile.evaluate("document.documentElement.scrollWidth - "
                              "document.documentElement.clientWidth") == 0)
    mobile.close()

    # ----------------------------------------------------------- print view
    pg.goto(f"http://127.0.0.1:{PORT}/reader.html#ch1", wait_until="networkidle")
    pg.wait_for_timeout(600)
    pg.emulate_media(media="print")
    pg.wait_for_timeout(250)
    check("print: white paper", pg.evaluate(
        "getComputedStyle(document.body).backgroundColor") == "rgb(255, 255, 255)")
    check("print: dark ink", pg.evaluate(
        "getComputedStyle(document.body).color") == "rgb(17, 17, 17)")
    check("print: chrome hidden", pg.evaluate(
        "getComputedStyle(document.querySelector('.nav')).display") == "none")
    check("print: support band hidden", pg.evaluate(
        "getComputedStyle(document.querySelector('.support-band')).display") == "none")
    check("print: solutions expanded", pg.evaluate(
        "getComputedStyle(document.querySelector('.tcard-solution')).display") == "block")
    pg.emulate_media(media="screen")

    pg.close()
    b.close()

print()
if errors:
    print("console/page errors:")
    for e in errors[:20]:
        print("   ", e)
else:
    print("no console errors")

print()
print(("ALL CHECKS PASSED" if not fails and not errors
       else f"{len(fails)} FAILURES: {fails}"))
sys.exit(1 if (fails or errors) else 0)
