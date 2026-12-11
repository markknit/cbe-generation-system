#!/usr/bin/env python3
"""deck_contact_sheet.py - one PNG contact sheet per deck (every slide as a thumbnail) for a person's visual review. No model call.

  python3 scripts/deck_contact_sheet.py DECK.pptx [DECK.pptx ...] --out DIR [--cols 5] [--width 360]

Renders each deck with LibreOffice (pptx -> pdf), rasterises the pages with pdftoppm and tiles them with the slide number.
LibreOffice rendering is close to, but not the same as, PowerPoint: fonts and autofit can differ. This is a first look,
not the native PowerPoint check.
"""
import argparse
import glob
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw


def render(deck, tmp, width):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, deck], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(deck))[0] + ".pdf")
    subprocess.run(["pdftoppm", "-png", "-scale-to-x", str(width), "-scale-to-y", "-1", pdf, os.path.join(tmp, "p")], check=True, timeout=300)
    return sorted(glob.glob(os.path.join(tmp, "p-*.png")), key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))


def sheet(deck, out_dir, cols, width):
    with tempfile.TemporaryDirectory() as tmp:
        pages = render(deck, tmp, width)
        if not pages:
            raise RuntimeError(f"no pages rendered for {deck}")
        ims = [Image.open(p).convert("RGB") for p in pages]
        w, h = ims[0].size
        pad, lab = 8, 18
        rows = (len(ims) + cols - 1) // cols
        title_h = 28
        S = Image.new("RGB", (cols * (w + pad) + pad, title_h + rows * (h + lab + pad) + pad), "white")
        d = ImageDraw.Draw(S)
        d.text((pad, 8), os.path.basename(deck) + f"  ({len(ims)} slides)", fill="black")
        for i, im in enumerate(ims):
            x = pad + (i % cols) * (w + pad); y = title_h + (i // cols) * (h + lab + pad)
            d.text((x, y), f"{i + 1}", fill="black")
            S.paste(im.resize((w, h)), (x, y + lab))
            d.rectangle([x - 1, y + lab - 1, x + w, y + lab + h], outline="#999999")
        os.makedirs(out_dir, exist_ok=True)
        p = os.path.join(out_dir, os.path.splitext(os.path.basename(deck))[0] + "_contact.png")
        S.save(p, optimize=True)
        return p, len(ims)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decks", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--width", type=int, default=360)
    a = ap.parse_args()
    bad = 0
    for dk in a.decks:
        try:
            p, n = sheet(dk, a.out, a.cols, a.width)
            print(f"OK {n:3d} slides  {p}")
        except Exception as e:  # one bad deck must not stop the others
            bad += 1
            print(f"FAIL {dk}: {e}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
