#!/usr/bin/env python3
"""
check_render.py - render a finished .pptx and look for words printed on top of each other (presentations branch).

check_text_fit.py reads the file's geometry; this reads what the renderer (LibreOffice) actually drew: it converts the deck to
PDF, takes every word's position (pdftotext -bbox) and reports pairs of words whose boxes overlap, which is what 'text spread
across a graphic' and 'labels piled on each other' look like. Hidden slides are not in the PDF; slide numbers reported are the
deck's own numbers (hidden slides counted).

  python3 scripts/check_render.py DECK.pptx [...]     exit 1 if any overlap
"""
import os, re, subprocess, sys, tempfile, zipfile, html


def hidden_slides(path):
    z = zipfile.ZipFile(path); h = []
    for n in sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)), key=lambda n: int(re.findall(r"\d+", n)[0])):
        h.append('show="0"' in z.read(n).decode("utf8")[:600])
    return h


def check(path, frac=0.25):
    out = []
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", d, path], capture_output=True, timeout=300)
        pdf = os.path.join(d, os.path.splitext(os.path.basename(path))[0] + ".pdf")
        if not os.path.exists(pdf):
            return [(0, "RENDER FAILED", "")]
        xml = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True).stdout
    shown = [i + 1 for i, hd in enumerate(hidden_slides(path)) if not hd]
    for pi, page in enumerate(re.findall(r"<page .*?</page>", xml, re.S)):
        sn = shown[pi] if pi < len(shown) else pi + 1
        ws = [(float(a), float(b), float(c), float(e), html.unescape(t)) for a, b, c, e, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', page)]
        seen = set()
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                a, b = ws[i], ws[j]
                ix = min(a[2], b[2]) - max(a[0], b[0]); iy = min(a[3], b[3]) - max(a[1], b[1])
                if ix > 0 and iy > 0 and ix * iy > frac * min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])):
                    k = (a[4], b[4])
                    if k not in seen:
                        seen.add(k); out.append((sn, a[4], b[4]))
    return out


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        r = check(p); bad += len(r)
        print(f"{os.path.basename(p)}: {len(r)} overlapping word pair(s)")
        by = {}
        for sn, a, b in r:
            by.setdefault(sn, []).append(f"'{a}'/'{b}'")
        for sn, v in by.items():
            print(f"   slide {sn}: {len(v)} pair(s), e.g. {', '.join(v[:3])}")
    sys.exit(1 if bad else 0)
