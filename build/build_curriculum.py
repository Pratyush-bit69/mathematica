#!/usr/bin/env python3
"""Extract the complete Stage 1-8 Video Curriculum + exact YouTube watch links
from Mathematics_for_AI_ML_Quant_Finance_YouTube_Curriculum.pdf into
assets/data/curriculum.js."""
import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET

PDF = os.environ.get("MATHEMATICA_YT_PDF") or os.path.expanduser(
    "~/Downloads/Mathematics_for_AI_ML_Quant_Finance_YouTube_Curriculum.pdf")
XML = "/tmp/yt_curr.xml"
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "data",
                   "curriculum.js")

# Map Stage 1-7 subtopics to the matching Treatise chapters so readers can
# jump seamlessly between video lectures and formal proofs.
CHAPTER_MAP = {
    "1.1": [8, 13], "1.2": [8, 13], "1.3": [8, 13], "1.4": [8, 13],
    "1.5": [8, 13], "1.6": [8, 13], "1.7": [8, 13], "1.8": [8, 13],
    "1.9": [8, 13], "1.10": [2, 8, 11, 27], "1.11": [8, 13],
    "2.1": [1, 2, 11], "2.2": [1, 11], "2.3": [3, 11], "2.4": [1, 3, 23, 24],
    "2.5": [3, 25],
    "3.1": [6, 26], "3.2": [6, 12], "3.3": [7, 12], "3.4": [6, 12],
    "3.5": [12], "3.6": [12, 14], "3.7": [12, 16, 28], "3.8": [7, 18, 29],
    "4.1": [4, 9, 14], "4.2": [4, 14], "4.3": [14], "4.4": [4, 14],
    "4.5": [14, 25], "4.6": [14], "4.7": [14, 16],
    "5.1": [3, 10, 15], "5.2": [10, 15], "5.3": [15], "5.4": [15],
    "5.5": [10, 15], "5.6": [15], "5.7": [15],
    "6.1": [12, 16, 19], "6.2": [9, 16, 29], "6.3": [16, 18], "6.4": [16],
    "6.5": [16], "6.6": [16, 19],
    "7.1": [15, 17, 26], "7.2": [17, 20], "7.3": [17], "7.4": [17, 21, 29],
    "7.5": [17, 21, 30], "7.6": [16, 17],
}


def join_tokens(items):
    """Join positioned XML text fragments cleanly without spurious spaces."""
    if not items:
        return ""
    items = sorted(items, key=lambda x: (round(x["y"] / 8), x["x"]))
    lines = []
    cur = []
    last_y = None
    for it in items:
        if last_y is None or abs(it["y"] - last_y) <= 8:
            cur.append(it)
            last_y = it["y"] if last_y is None else (last_y + it["y"]) / 2
        else:
            lines.append(cur)
            cur = [it]
            last_y = it["y"]
    if cur:
        lines.append(cur)

    out_lines = []
    for ln in lines:
        ln.sort(key=lambda x: x["x"])
        s = ""
        for i, it in enumerate(ln):
            t = it["text"]
            if i > 0:
                prev = ln[i - 1]
                gap = it["x"] - (prev["x"] + prev["w"])
                if gap > 2.5 and not s.endswith((" ", "-", "/", "(", "—")) and not t.startswith((" ", ",", ".", ";", ":", ")", "!", "?", "-")):
                    s += " "
            s += t
        out_lines.append(s.strip())

    # Join wrapped lines, de-hyphenating line breaks
    res = ""
    for i, ln in enumerate(out_lines):
        if not ln:
            continue
        if not res:
            res = ln
        elif res.endswith("-") and not res.endswith(" -") and ln[:1].islower():
            res = res[:-1] + ln
        else:
            res += " " + ln
    res = re.sub(r"\s+([,.;:!?\)])", r"\1", res)
    res = re.sub(r"\(\s+", "(", res)
    res = re.sub(r"\s{2,}", " ", res).strip()
    return res


def extract_videos(items):
    """Group column items into ordered video objects [{title, meta, url}]."""
    # Filter out raw printed URL lines (starts with https:// or v= or fontspec for URLs)
    videos = []
    cur = None
    # Sort strictly by y then x
    ordered = sorted(items, key=lambda it: (round(it["y"] / 7), it["x"]))

    for it in ordered:
        t = it["text"].strip()
        if not t:
            continue
        href = it["href"]
        # Skip plain printed URL lines (font size <= 11 in the PDF is the URL line)
        if (it["size"] <= 11
                or re.match(r"^(https?://|https?$|://www\.|v$|v=|=[A-Za-z0-9_-]{6,}|youtube\.com|www\.youtube)", t)
                or it["is_url_font"]):
            continue
        if href:
            if cur is None or cur["url"] != href:
                cur = {"url": href, "title_items": [], "meta_items": []}
                videos.append(cur)
            cur["title_items"].append(it)
        else:
            if cur is not None:
                cur["meta_items"].append(it)

    out = []
    for v in videos:
        vid_id = v["url"].split("v=")[-1] if "v=" in v["url"] else ""
        # Drop any residual URL-id fragments that wrapped after a hyphen in the video ID
        clean_meta_items = [
            it for it in v["meta_items"]
            if not (vid_id and len(it["text"].strip()) >= 3 and it["text"].strip() in vid_id)
        ]
        title = re.sub(r"-\s+([A-Za-z])", r"-\1", join_tokens(v["title_items"]))
        meta = join_tokens(clean_meta_items).strip()
        # Strip any residual URL fragments and anything trailing after ')'
        meta = re.sub(r"\s*https?:?.*$", "", meta).strip()
        meta = re.sub(r"\s*v\s*=\s*\S+", "", meta).strip()
        if ")" in meta:
            meta = meta.split(")", 1)[0]
        meta = re.sub(r"-\s+([A-Za-z])", r"-\1", meta)
        meta_clean = meta.strip("() ,-").strip()
        # Extract duration if present
        dur = ""
        m_dur = re.search(r"(\d+h\s*\d*m?(?:\s*\d+s)?|\d+m(?:\s*\d+s)?|\d+s)\s*$", meta_clean)
        if m_dur:
            dur = m_dur.group(1).strip()
            channel = meta_clean[:m_dur.start()].rstrip(", -(").strip()
        else:
            channel = meta_clean
        # Also catch duration inside title if channel/meta had none
        if not dur:
            m_td = re.search(r"\(([^)]*?(\d+h\s*\d*m?|\d+m(?:\s*\d+s)?))\)\s*$", title)
            if m_td:
                dur = m_td.group(2).strip()
                inner = m_td.group(1)[:m_td.group(1).rfind(dur)].rstrip(", -").strip()
                if inner and not channel:
                    channel = inner
                title = title[:m_td.start()].strip()
        out.append({
            "title": title,
            "channel": channel,
            "duration": dur,
            "url": v["url"],
        })
    return out


def main():
    if not os.path.exists(XML):
        subprocess.run(["pdftohtml", "-xml", "-noframes", "-i", "-q",
                        PDF, XML[:-4]], check=True)

    tree = ET.parse(XML)
    root = tree.getroot()

    # Identify fontspecs: URL font is small gray courier/mono or color #...
    font_info = {}
    for p in root.findall("page"):
        for fs in p.findall("fontspec"):
            font_info[fs.attrib["id"]] = {
                "size": int(fs.attrib["size"]),
                "family": fs.attrib.get("family", ""),
                "color": fs.attrib.get("color", ""),
            }

    # Build a single continuous vertical stream across all 12 pages
    stream = []
    y_offset = 0
    for p in root.findall("page"):
        pno = int(p.attrib["number"])
        ph = int(p.attrib["height"])
        for t in p.findall("text"):
            y = int(t.attrib["top"])
            x = int(t.attrib["left"])
            w = int(t.attrib["width"])
            fid = t.attrib["font"]
            txt = "".join(t.itertext())
            if not txt.strip():
                continue
            # Skip page footer ("Page X of 12")
            if y > ph - 60:
                continue
            a = t.find(".//a")
            href = a.attrib.get("href", "") if a is not None else ""
            fi = font_info.get(fid, {})
            is_url_font = fi.get("size", 14) <= 11 and (
                "http" in txt or "youtube" in txt or txt.strip().startswith(("v=", "://", "/watch"))
            )
            stream.append({
                "page": pno,
                "y": y_offset + y,
                "raw_y": y,
                "x": x,
                "w": w,
                "font": fid,
                "size": fi.get("size", 14),
                "bold": t.find("b") is not None,
                "text": txt,
                "href": href,
                "is_url_font": is_url_font,
            })
        y_offset += ph + 40

    # Group into visual lines for detecting headings and subtopic row starts
    lines = []
    for it in sorted(stream, key=lambda d: (d["y"], d["x"])):
        if lines and abs(lines[-1]["y"] - it["y"]) <= 8:
            lines[-1]["items"].append(it)
        else:
            lines.append({"y": it["y"], "items": [it]})

    # Locate Stage headings, Part headings, Subtopic starts (x < 100 and matches N.M), and Stage 8
    stages = []
    stage8_y = None
    cur_stage = None
    row_markers = []  # (y, stage_idx, subtopic_num)

    for ln in lines:
        full_txt = join_tokens(ln["items"])
        left_items = [it for it in ln["items"] if it["x"] < 270]
        left_txt = join_tokens(left_items)

        m_st = re.match(r"^Stage\s+(\d+)\s*:\s*(.*)$", full_txt)
        if m_st and ln["items"][0]["size"] >= 16:
            st_num = int(m_st.group(1))
            if st_num == 8:
                stage8_y = ln["y"]
                break
            cur_stage = {
                "num": st_num,
                "title": m_st.group(2).strip(),
                "y": ln["y"],
                "desc_lines": [],
                "subtopics": [],
            }
            stages.append(cur_stage)
            continue

        # Continuation of stage title (same large font right below)
        if cur_stage and ln["y"] - cur_stage["y"] < 35 and ln["items"][0]["size"] >= 16:
            cur_stage["title"] += " " + full_txt
            continue

        # Detect subtopic row start in col 1 (e.g. "1.1 Right-Triangle...")
        if cur_stage and left_items and left_items[0]["x"] < 95:
            m_sub = re.match(r"^(\d+\.\d+)\s+(\S.*)$", left_txt)
            if m_sub:
                num = m_sub.group(1)
                if int(num.split(".")[0]) == cur_stage["num"]:
                    row_markers.append((ln["y"], len(stages) - 1, num))

    # Extract each stage's intro description (between stage heading and first table header/subtopic)
    for si, st in enumerate(stages):
        first_row_y = next((y for y, sidx, _ in row_markers if sidx == si), st["y"] + 200)
        desc_items = [
            it for it in stream
            if st["y"] + 35 < it["y"] < first_row_y - 25
            and it["size"] < 16
            and not re.match(r"^(Part \d|Subtopic|Step 1|Step 2|Scope|Lecture|Exercises)", it["text"].strip())
        ]
        # Filter out table header lines ("Subtopic & Mathematical Scope" etc.)
        desc_lines = []
        for ln in lines:
            if st["y"] + 35 < ln["y"] < first_row_y - 5:
                t = join_tokens(ln["items"])
                if any(k in t for k in ("Subtopic & Mathematical", "Step 1: Visual", "Part 1A:", "Part 1B:", "Scope Lecture Exercises")):
                    break
                if ln["items"][0]["size"] < 16:
                    desc_lines.append(t)
        st["description"] = " ".join(desc_lines).strip()

    # Slice stream items into each subtopic row
    row_markers.sort(key=lambda r: r[0])
    for idx, (y0, sidx, num) in enumerate(row_markers):
        if idx + 1 < len(row_markers):
            y1 = row_markers[idx + 1][0] - 4
            # If next row belongs to next stage, cap before next stage heading
            next_sidx = row_markers[idx + 1][1]
            if next_sidx != sidx:
                y1 = min(y1, stages[next_sidx]["y"] - 8)
        else:
            y1 = (stage8_y - 8) if stage8_y else 10**9

        row_items = [
            it for it in stream
            if y0 - 4 <= it["y"] < y1
        ]
        # Drop repeated page table headers inside a row slice
        clean_items = []
        for it in row_items:
            # Check if line is a table header or Part 1B divider
            if any(h in it["text"] for h in ("Subtopic & Mathematical", "Step 1: Visual Intuition", "Step 2: Worked Examples", "Part 1B:")):
                continue
            if it["text"].strip() in ("Scope", "Lecture", "Exercises", "Mathematical") and it["raw_y"] < 110:
                continue
            clean_items.append(it)

        col1 = [it for it in clean_items if it["x"] < 278]
        col2 = [it for it in clean_items if 278 <= it["x"] < 555]
        col3 = [it for it in clean_items if it["x"] >= 555]

        # In col1, bold items (or size/font of title) form the subtopic title; rest is scope
        title_items = [it for it in col1 if it["bold"] or it["font"] in ("10",)]
        # Actually check by font of first item in col1
        if col1:
            first_font = col1[0]["font"]
            title_items = [it for it in col1 if it["font"] == first_font]
            scope_items = [it for it in col1 if it["font"] != first_font]
        else:
            title_items, scope_items = [], []

        raw_title = join_tokens(title_items)
        # Strip leading "1.1 "
        title = re.sub(r"^\d+\.\d+\s+", "", raw_title).strip()
        scope = join_tokens(scope_items)

        step1 = extract_videos(col2)
        step2 = extract_videos(col3)

        stages[sidx]["subtopics"].append({
            "id": num,
            "title": title,
            "scope": scope,
            "chapters": CHAPTER_MAP.get(num, []),
            "lectures": step1,
            "practice": step2,
        })

    # Clean temporary fields on stages
    for st in stages:
        st.pop("y", None)
        st.pop("desc_lines", None)
        st["title"] = re.sub(r"\s+", " ", st["title"]).strip()

    # Stage 8: Cross-Domain Synthesis (exact content from page 12 of YouTube Curriculum PDF)
    synthesis = [
        {
            "pillar": "Trigonometry & Complex Analysis",
            "ai": "RoPE & sinusoidal positional encodings in Transformers, Fourier Neural Operators (FNOs), and hyperbolic tanh activations.",
            "quant": "Spectral cycle extraction via Fast Fourier Transform (FFT) and characteristic function pricing (Carr-Madan / Heston).",
            "chapters": [2, 8, 11, 13],
        },
        {
            "pillar": "Multivariable Calculus & Differential Equations",
            "ai": "Backpropagation via reverse-mode VJP Jacobian chain rules, Hessian curvature in loss landscapes, and Neural ODEs.",
            "quant": "Option Greeks (Delta, Gamma, Vega, Theta) via sensitivity calculus and Black-Scholes / Dupire PDE finite-difference grids.",
            "chapters": [6, 7, 12, 18],
        },
        {
            "pillar": "Linear Algebra & Spectral Theory",
            "ai": "Singular Value Decomposition (SVD), LoRA low-rank weight adaptation (ΔW = BA), PCA embeddings, and attention matrix projections.",
            "quant": "Statistical arbitrage eigen-portfolios, Yield Curve PCA (Level, Slope, Curvature), and Cholesky-correlated Monte Carlo factors.",
            "chapters": [4, 9, 14],
        },
        {
            "pillar": "Probability, Statistics & Information Theory",
            "ai": "Cross-entropy loss, KL divergence regularization in VAEs & RLHF, Bayesian MAP estimation, and PAC/Hoeffding generalization bounds.",
            "quant": "Fat-tailed Student-t risk modeling, regime-switching Markov chains, maximum likelihood GARCH volatility, and Value at Risk (VaR/CVaR).",
            "chapters": [10, 15],
        },
        {
            "pillar": "Convex Optimization & Learning Theory",
            "ai": "SGD, Momentum, AdamW, proximal L1/Lasso sparsity, KKT duality for SVMs, and Polyak-Łojasiewicz global convergence.",
            "quant": "Markowitz mean-variance quadratic programming, Black-Litterman Bayesian allocation, and Kelly optimal log-wealth sizing.",
            "chapters": [9, 16],
        },
        {
            "pillar": "Stochastic Calculus, Measure Theory & Control",
            "ai": "Score-based Denoising Diffusion Models (forward/reverse SDEs), Bellman optimality contraction, and PPO / DPO policy optimization.",
            "quant": "Brownian motion quadratic variation, Itô's Lemma, Girsanov risk-neutral measure Q, Heston/Merton jumps, and Almgren-Chriss execution.",
            "chapters": [17, 19, 20, 21],
        },
    ]

    total_subtopics = sum(len(s["subtopics"]) for s in stages)
    total_videos = sum(
        len(sub["lectures"]) + len(sub["practice"])
        for s in stages for sub in s["subtopics"]
    )
    unique_urls = set(
        v["url"] for s in stages for sub in s["subtopics"]
        for v in (sub["lectures"] + sub["practice"])
    )

    data = {
        "meta": {
            "title": "Complete Basic-to-PhD Visual & Practice Video Curriculum",
            "subtitle": "Part II of the Unabridged Treatise — 7 Progressive Stages + Stage 8 Cross-Domain Synthesis",
            "protocol": "For each subtopic, follow the two-step mastery protocol: watch the Step 1 Visual Intuition & Concept Lecture to build geometric understanding, then immediately work through the paired Step 2 Worked Examples & Practice Video on paper before checking the derivation.",
            "stats": {
                "stages": len(stages),
                "subtopics": total_subtopics,
                "videos": total_videos,
                "uniqueUrls": len(unique_urls),
            },
        },
        "stages": stages,
        "synthesis": synthesis,
    }

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("window.CURRICULUM = ")
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    print(f"Wrote {OUT} ({os.path.getsize(OUT)/1024:.1f} KB)")
    print(f"Stages: {len(stages)} | Subtopics: {total_subtopics} | Videos: {total_videos} ({len(unique_urls)} unique URLs)")
    for s in stages:
        v_cnt = sum(len(sub["lectures"]) + len(sub["practice"]) for sub in s["subtopics"])
        empty = [sub["id"] for sub in s["subtopics"] if not sub["lectures"] or not sub["practice"]]
        print(f"  Stage {s['num']}: {len(s['subtopics']):2d} subtopics, {v_cnt:3d} videos | {s['title'][:58]} | empty={empty}")


if __name__ == "__main__":
    main()
