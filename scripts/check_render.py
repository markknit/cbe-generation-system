#!/usr/bin/env python3
"""
check_render.py - render a finished .pptx and look for words printed on top of each other (presentations branch).

check_text_fit.py reads the file's geometry; this reads what the renderer (LibreOffice) actually drew: it converts the deck to
PDF, takes every word's position (pdftotext -bbox) and reports pairs of words whose boxes overlap, which is what 'text spread
across a graphic' and 'labels piled on each other' look like. Hidden slides are not in the PDF; slide numbers reported are the
deck's own numbers (hidden slides counted).

  python3 scripts/check_render.py DECK.pptx [...]     exit 1 if any overlap

check_strokes() (RO2, 2026-12-11) reads the saved slide XML instead: a free label (a zero-inset text box whose lines fit on one
line each, as figure labels are drawn) whose inked area is crossed by a drawn line, rectangle edge or ellipse outline (point dots
included). RO1 sees only text on text; RO2 sees text on drawing (phys_1_5 L4: 'Amina (A), 40 kg' across a support line,
'Log fulcrum (pivot)' across the pivot circle, '200 N' across a force arrow).
"""
import math, os, re, subprocess, sys, tempfile, zipfile, html
from pathlib import Path


def hidden_slides(path):
    z = zipfile.ZipFile(path); h = []
    for n in sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)), key=lambda n: int(re.findall(r"\d+", n)[0])):
        h.append('show="0"' in z.read(n).decode("utf8")[:600])
    return h


def check(path, frac=0.25, pdf=None):
    if pdf is not None:
        return check_pdf(path, pdf, frac)
    with tempfile.TemporaryDirectory() as d:
        profile = Path(d, "lo_profile").as_uri()
        subprocess.run(["soffice", f"-env:UserInstallation={profile}", "--headless", "--convert-to", "pdf", "--outdir", d, path],
                       capture_output=True, timeout=300)
        return check_pdf(path, os.path.join(d, os.path.splitext(os.path.basename(path))[0] + ".pdf"), frac)


def check_pdf(path, pdf, frac):
    out = []
    if not os.path.exists(pdf):
        return [(0, "RENDER FAILED", "")]
    xml = subprocess.check_output(["pdftotext", "-bbox", pdf, "-"], text=True)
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


EMU = 914400.0
_FONTS = {}


def _ink_w(text, pt, bold):
    from PIL import ImageFont
    k = (pt, bold)
    if k not in _FONTS:
        _FONTS[k] = ImageFont.truetype(os.path.expanduser(f"~/.fonts/carlito/Carlito-{'Bold' if bold else 'Regular'}.ttf"), int(round(pt * 10)))
    return _FONTS[k].getlength(text) / 10 / 72


TRIM = 0.08   # inches ignored at each end of a stroke: a leader line ends at its label by design


def _seg_hits(x1, y1, x2, y2, trim, b):
    L = math.hypot(x2 - x1, y2 - y1)
    if trim and L > 0:
        t = min(TRIM, L / 4)
        ux, uy = (x2 - x1) / L * t, (y2 - y1) / L * t
        x1, y1, x2, y2 = x1 + ux, y1 + uy, x2 - ux, y2 - uy
    t0, t1 = 0.0, 1.0
    dx, dy = x2 - x1, y2 - y1
    for p_, q in ((-dx, x1 - b[0]), (dx, b[2] - x1), (-dy, y1 - b[1]), (dy, b[3] - y1)):
        if abs(p_) < 1e-12:
            if q <= 0:
                return False
        else:
            r = q / p_
            if p_ < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
        if t0 >= t1:
            return False
    return True


def _xfrm(sp):
    m = re.search(r'<a:xfrm([^>]*)>\s*<a:off x="(-?\d+)" y="(-?\d+)"/>\s*<a:ext cx="(\d+)" cy="(\d+)"/>', sp)
    if not m:
        return None
    return m.group(1), int(m.group(2)) / EMU, int(m.group(3)) / EMU, int(m.group(4)) / EMU, int(m.group(5)) / EMU


def slide_strokes_and_labels(xml):
    segs, labels = [], []
    for sp in re.findall(r"<p:(?:sp|cxnSp)>.*?</p:(?:sp|cxnSp)>", xml, re.S):
        xf = _xfrm(sp)
        if not xf:
            continue
        attrs, x, y, w, h = xf
        prst = (re.search(r'prstGeom prst="(\w+)"', sp) or [None, None])[1]
        if "<p:txBody>" not in sp:
            ln = re.search(r"<a:ln[^>]*>(.*?)</a:ln>", sp, re.S)
            if not ln or "<a:noFill/>" in ln.group(1) or "solidFill" not in ln.group(1):
                continue
            cm = re.search(r'srgbClr val="([0-9A-Fa-f]{6})"', ln.group(1))
            if cm and sum(int(cm.group(1)[i:i + 2], 16) * k for i, k in ((0, .299), (2, .587), (4, .114))) > 200:
                continue   # light grid lines: text over a faint grid stays readable
            if prst == "line":
                fv, fh = 'flipV="1"' in attrs, 'flipH="1"' in attrs
                x1, x2 = (x + w, x) if fh else (x, x + w)
                y1, y2 = (y + h, y) if fv else (y, y + h)
                segs.append((x1, y1, x2, y2, True))
            elif prst in ("rect", "roundRect"):
                segs += [(x, y, x + w, y, False), (x + w, y, x + w, y + h, False), (x + w, y + h, x, y + h, False), (x, y + h, x, y, False)]
            elif prst == "ellipse":
                cx, cy, rx, ry = x + w / 2, y + h / 2, w / 2, h / 2
                pts = [(cx + rx * math.cos(2 * math.pi * i / 32), cy + ry * math.sin(2 * math.pi * i / 32)) for i in range(33)]
                segs += [(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], False) for i in range(32)]
            continue
        body = re.search(r"<a:bodyPr([^>]*)>", sp)
        if not body or 'lIns="0"' not in body.group(1) or 'anchor="ctr"' not in body.group(1):
            continue
        paras = re.findall(r"<a:p>(.*?)</a:p>", sp, re.S)
        lines = []
        for para in paras:
            t = html.unescape("".join(re.findall(r"<a:t>(.*?)</a:t>", para, re.S)))
            szm = re.search(r'<a:rPr[^>]*sz="(\d+)"', para)
            if not t.strip() or not szm:
                continue
            pt, bold = int(szm.group(1)) / 100, bool(re.search(r'<a:rPr[^>]*b="1"', para))
            lines.append((t, pt, bold, ("r" if 'algn="r"' in para else "c" if 'algn="ctr"' in para else "l")))
        if not lines:
            continue
        ws = [_ink_w(t, pt, b) for t, pt, b, _ in lines]
        if max(ws) > w + 0.02:   # wraps: body text, not a figure label
            continue
        lh = sum(pt * 1.2 / 72 for _, pt, _, _ in lines)
        top = y + h / 2 - lh / 2
        for (t, pt, b, al), lw in zip(lines, ws):
            x0 = x if al == "l" else x + w - lw if al == "r" else x + (w - lw) / 2
            ink_h = pt * 0.7 / 72   # cap height to baseline plus a little: the strokes of the letters, not the line box
            cy = top + pt * 1.2 / 72 * 0.55
            labels.append((t, (x0 + 0.03, cy - ink_h / 2, x0 + lw - 0.03, cy + ink_h / 2)))
            top += pt * 1.2 / 72
    return segs, labels


def check_strokes(path):
    """RO2: [(slide, label text)] for every free label crossed by a drawn stroke. Slide numbers count hidden slides."""
    z = zipfile.ZipFile(path)
    names = sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)), key=lambda n: int(re.findall(r"\d+", n)[0]))
    out = []
    for i, n in enumerate(names, 1):
        xml = z.read(n).decode("utf8")
        if 'show="0"' in xml[:600]:
            continue
        segs, labels = slide_strokes_and_labels(xml)
        for t, b in labels:
            if any(_seg_hits(*g, b) for g in segs):
                out.append((i, t))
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
        r2 = check_strokes(p); bad += len(r2)
        print(f"{os.path.basename(p)}: {len(r2)} label(s) crossed by a line or shape (RO2)")
        for sn, t in r2:
            print(f"   slide {sn}: '{t}'")
    sys.exit(1 if bad else 0)
