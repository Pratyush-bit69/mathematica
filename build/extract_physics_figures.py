#!/usr/bin/env python3
"""Extract all 32 verified scientific figures from the Physics Compendium PDF."""
import os
import re
import shutil
import subprocess
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDF = os.path.join(ROOT, "assets", "pdf", "TheCompleteCompendiumofPhysicsZerotoHero.pdf")
OUT_DIR = os.path.join(ROOT, "assets", "img", "physics")
TMP_DIR = "/tmp/physpdf_imgs"


def main():
    if not os.path.exists(PDF):
        raise SystemExit(f"Physics PDF not found: {PDF}")

    os.makedirs(OUT_DIR, exist_ok=True)
    if os.path.exists(TMP_DIR):
        shutil.rmtree(TMP_DIR)
    os.makedirs(TMP_DIR, exist_ok=True)

    # List embedded images to map RGB image numbers (skipping page 1 cover & smasks)
    lst = subprocess.check_output(["pdfimages", "-list", PDF], text=True)
    fig_records = []
    for line in lst.splitlines():
        m = re.match(r"^\s*(\d+)\s+(\d+)\s+(image|smask)\s+\d+\s+\d+\s+(\S+)", line)
        if not m:
            continue
        page = int(m.group(1))
        num = int(m.group(2))
        kind = m.group(3)
        if page == 1:
            continue
        if kind == "image":
            fig_records.append((page, num))

    print(f"Found {len(fig_records)} figure RGB images in PDF (pages {fig_records[0][0]}..{fig_records[-1][0]})")
    if len(fig_records) != 32:
        raise RuntimeError(f"Expected 32 figures, found {len(fig_records)}")

    # Extract only pages 40..209 using -png -p (includes page numbers) or simply extract all and pick by index
    subprocess.run(
        ["pdfimages", "-png", "-f", "40", "-l", "209", PDF, os.path.join(TMP_DIR, "img")],
        check=True,
    )
    extracted = sorted(f for f in os.listdir(TMP_DIR) if f.endswith(".png"))
    # pdfimages outputs pairs: img-000.png (image), img-001.png (smask), ...
    rgb_files = extracted[0::2]
    mask_files = extracted[1::2]
    if len(rgb_files) != 32:
        raise RuntimeError(f"Expected 32 RGB PNGs in {TMP_DIR}, got {len(rgb_files)}")

    total_bytes = 0
    for idx, (rgb_name, mask_name, (page, _)) in enumerate(zip(rgb_files, mask_files, fig_records), 1):
        rgb_path = os.path.join(TMP_DIR, rgb_name)
        mask_path = os.path.join(TMP_DIR, mask_name)
        im = Image.open(rgb_path).convert("RGBA")
        # Composite onto crisp white background (in case smask or alpha is present)
        if os.path.exists(mask_path):
            mask = Image.open(mask_path).convert("L")
            if mask.size == im.size:
                im.putalpha(mask)
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])

        # Resize smoothly if wider than 1600px for crisp 2x display & compact bundle size
        max_w = 1600
        if bg.width > max_w:
            new_h = round(bg.height * (max_w / bg.width))
            bg = bg.resize((max_w, new_h), Image.Resampling.LANCZOS)

        out_name = f"fig-{idx:02d}-ch{idx}.png"
        out_path = os.path.join(OUT_DIR, out_name)
        bg.save(out_path, "PNG", optimize=True)
        sz = os.path.getsize(out_path)
        total_bytes += sz
        print(f"  [{idx:02d}/32] p.{page:<3d} -> {out_name} ({bg.width}x{bg.height}, {sz // 1024} KB)")

    shutil.rmtree(TMP_DIR, ignore_errors=True)
    print(f"Done: 32 figures saved to {OUT_DIR} (total {total_bytes / (1024 * 1024):.2f} MB)")


if __name__ == "__main__":
    main()
