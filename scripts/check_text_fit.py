#!/usr/bin/env python3
"""
check_text_fit.py - measure every text shape in a finished .pptx against its own box (presentations branch).

The build-time layout check only covers the body regions it lays out itself. Fixed shapes (unit-map rows, pills,
tiles, bubbles, cards, table cells, timers) are not covered, so a long title can spill out of its box. This reads the
saved file, wraps each shape's text with Calibri-compatible metrics (Carlito) and reports shapes whose text is taller
than the shape (or a single word wider than it).

  python3 scripts/check_text_fit.py DECK.pptx [DECK.pptx ...] [--tol 0.04]    exit 1 if any overflow
"""
import re, sys, zipfile, argparse, os, html
from PIL import ImageFont

EMU = 914400
FONTS = {}
for d in (os.path.expanduser("~/.fonts/carlito"), "/usr/share/fonts/truetype/crosextra"):
    for k, n in (("r", "Carlito-Regular.ttf"), ("b", "Carlito-Bold.ttf"), ("i", "Carlito-Italic.ttf"), ("bi", "Carlito-BoldItalic.ttf")):
        if os.path.exists(os.path.join(d, n)) and k not in FONTS:
            FONTS[k] = os.path.join(d, n)
_cache = {}


def width(text, pt, bold, ital):
    key = ("bi" if bold and ital else "b" if bold else "i" if ital else "r", round(pt * 4))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONTS[key[0]], int(round(pt * 10)))   # 10 px per pt, so width/10/72 = inches
    return _cache[key].getlength(text) / 10 / 72


def para_lines(runs, box_w):
    """runs: [(text, pt, bold, ital)] -> (line count, tallest pt, widest unbreakable word)"""
    toks = []
    for t, pt, b, i in runs:
        for w in re.findall(r"\S+\s*|\s+", t):
            toks.append((w, pt, b, i))
    lines, cur, maxpt, widest = 1, 0.0, max([r[1] for r in runs] or [12]), 0.0
    for w, pt, b, i in toks:
        ww = width(w.rstrip(), pt, b, i); full = width(w, pt, b, i); widest = max(widest, ww)
        if cur + ww > box_w and cur > 0:
            lines += 1; cur = 0.0
        cur += full
    return lines, maxpt, widest


def check(path, tol):
    z = zipfile.ZipFile(path); out = []
    names = sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)), key=lambda n: int(re.findall(r"\d+", n)[0]))
    for n in names:
        sn = int(re.findall(r"\d+", n)[0]); x = z.read(n).decode("utf8")
        for sp in re.findall(r"<p:sp>.*?</p:sp>", x, re.S):
            m = re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/><a:ext cx="(\d+)" cy="(\d+)"/>', sp)
            if not m or "<a:t>" not in sp:
                continue
            w, h = int(m[3]) / EMU, int(m[4]) / EMU
            bp = re.search(r"<a:bodyPr([^>]*)>", sp); bps = bp[1] if bp else ""
            ins = lambda k, d: int(re.search(k + r'="(\d+)"', bps)[1]) / EMU if re.search(k + r'="(\d+)"', bps) else d
            l, r_, t, b = ins("lIns", 0.1), ins("rIns", 0.1), ins("tIns", 0.05), ins("bIns", 0.05)
            if "wrap=\"none\"" in bps:
                continue
            tot, worst_word, txt = 0.0, 0.0, ""
            for p in re.findall(r"<a:p>.*?</a:p>", sp, re.S):
                ml = re.search(r'marL="(\d+)"', p); indent = int(ml[1]) / EMU if ml else 0
                runs = []
                for rr in re.findall(r"<a:r>.*?</a:r>", p, re.S):
                    tx = html.unescape("".join(re.findall(r"<a:t>(.*?)</a:t>", rr, re.S)))
                    sz = re.search(r'sz="(\d+)"', rr); pt = int(sz[1]) / 100 if sz else 18
                    runs.append((tx, pt, 'b="1"' in rr.split("</a:rPr>")[0][:300], 'i="1"' in rr.split("</a:rPr>")[0][:300]))
                if not runs:
                    sz = re.search(r'<a:endParaRPr[^>]*sz="(\d+)"', p); tot += (int(sz[1]) / 100 if sz else 12) * 1.2 / 72; continue
                ln, mp, wd = para_lines(runs, max(0.2, w - l - r_ - indent))
                sa = re.search(r'<a:spcAft><a:spcPts val="(\d+)"', p); sb = re.search(r'<a:spcBef><a:spcPts val="(\d+)"', p)
                lsp = re.search(r'<a:lnSpc><a:spcPct val="(\d+)"', p); f = (int(lsp[1]) / 100000) if lsp else 1.0
                tot += ln * mp * 1.2 * f / 72 + (int(sa[1]) / 100 if sa else 0) / 72 + (int(sb[1]) / 100 if sb else 0) / 72
                worst_word = max(worst_word, wd - (w - l - r_ - indent)); txt += "".join(r[0] for r in runs) + " "
            if tot + t + b > h + tol and not re.search(r"<a:normAutofit", sp):
                out.append((sn, round(tot + t + b - h, 2), round(h, 2), txt.strip()[:70]))
            elif worst_word > 0.02:
                out.append((sn, 0, round(h, 2), "WORD TOO WIDE: " + txt.strip()[:60]))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("decks", nargs="+"); ap.add_argument("--tol", type=float, default=0.04)
    a = ap.parse_args(); bad = 0
    for d in a.decks:
        r = check(d, a.tol); bad += len(r)
        print(f"{os.path.basename(d)}: {len(r)} overflow(s)")
        for sn, over, h, t in r:
            print(f"   slide {sn}: +{over} in over a {h} in box: {t}")
    sys.exit(1 if bad else 0)
