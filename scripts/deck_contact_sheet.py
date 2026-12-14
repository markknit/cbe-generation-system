#!/usr/bin/env python3
"""deck_contact_sheet.py - one PNG contact sheet per deck (every slide as a thumbnail) for a person's visual review. No model call.

  python3 scripts/deck_contact_sheet.py DECK.pptx [DECK.pptx ...] --out DIR [--cols 5] [--width 360] [--cuda]

Renders each deck with LibreOffice (pptx -> pdf), rasterises the pages with pdftoppm and tiles them with the slide number.
LibreOffice rendering is close to, but not the same as, PowerPoint: fonts and autofit can differ. This is a first look,
not the native PowerPoint check.
With --cuda, rasterise at twice the thumbnail width and downsample on CUDA.
PDF conversion, rasterisation, labelling and PNG encoding run on CPU.
"""
import argparse
import glob
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw


def render(deck, tmp, width):
    profile = Path(tmp, "lo_profile").as_uri()
    pdf_filter = 'pdf:impress_pdf_Export:{"ExportHiddenSlides":{"type":"boolean","value":"true"}}'
    subprocess.run(["soffice", f"-env:UserInstallation={profile}", "--headless", "--convert-to", pdf_filter, "--outdir", tmp, deck], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(deck))[0] + ".pdf")
    subprocess.run(["pdftoppm", "-png", "-scale-to-x", str(width), "-scale-to-y", "-1", pdf, os.path.join(tmp, "p")], check=True, timeout=300)
    pages = sorted(glob.glob(os.path.join(tmp, "p-*.png")), key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))
    with zipfile.ZipFile(deck) as pptx:
        expected = sum(name.startswith("ppt/slides/slide") and name.endswith(".xml") for name in pptx.namelist())
    if len(pages) != expected:
        raise RuntimeError(f"rendered {len(pages)} of {expected} slides, including hidden slides")
    return pages


def cuda_thumbnails(images, width):
    import torch
    from torch.nn.functional import interpolate

    first = images[0]
    height = round(width * first.height / first.width)
    pages = torch.stack([
        torch.frombuffer(bytearray(im.tobytes()), dtype=torch.uint8).view(im.height, im.width, 3)
        for im in images
    ]).to(device="cuda", dtype=torch.float32).permute(0, 3, 1, 2)
    resized = interpolate(pages, size=(height, width), mode="bilinear", align_corners=False, antialias=True)
    thumbnails = resized.round().clamp_(0, 255).to(torch.uint8).permute(0, 2, 3, 1).contiguous().cpu()
    return [Image.frombytes("RGB", (width, height), page.numpy().tobytes()) for page in thumbnails]


def sheet(deck, out_dir, cols, width, cuda=False):
    with tempfile.TemporaryDirectory() as tmp:
        pages = render(deck, tmp, 2 * width if cuda else width)
        if not pages:
            raise RuntimeError(f"no pages rendered for {deck}")
        ims = [Image.open(p).convert("RGB") for p in pages]
        if cuda:
            ims = cuda_thumbnails(ims, width)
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
            S.paste(im if im.size == (w, h) else im.resize((w, h)), (x, y + lab))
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
    ap.add_argument("--cuda", action="store_true", help="require CUDA thumbnail resizing")
    a = ap.parse_args()
    if a.cuda:
        import torch

        if not torch.cuda.is_available():
            ap.error("CUDA is unavailable")
        print(f"Thumbnail device: {torch.cuda.get_device_name(0)} (CUDA)")
    bad = 0
    for dk in a.decks:
        try:
            p, n = sheet(dk, a.out, a.cols, a.width, a.cuda)
            print(f"OK {n:3d} slides{' resized on CUDA' if a.cuda else ''}  {p}")
        except Exception as e:  # one bad deck must not stop the others
            bad += 1
            print(f"FAIL {dk}: {e}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
