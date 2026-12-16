#!/usr/bin/env python3
"""ref_figures.py DECK.pptx SPEC.json OUT.pdf - the deck's figure, diagram and table slides as one PDF (for printing or a blackboard copy)."""
import json, os, subprocess, sys, tempfile
deck, spec, out = sys.argv[1:4]
existing_pdf = sys.argv[4] if len(sys.argv) == 5 else None
s = json.load(open(spec))
# deck slide order: 1 title, 2-4 hidden teacher slides, 5 unit map, 6 goals, [safety], phase slides ...; the PDF export skips hidden ones
import zipfile, re
z = zipfile.ZipFile(deck)
names = sorted([n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)], key=lambda n: int(re.findall(r"\d+", n)[0]))
hidden = [i for i, n in enumerate(names) if 'show="0"' in z.read(n).decode("utf8", "ignore")[:600]]
keep = []
want = {x["title"] for x in s["slides"] if any(b["type"] in ("figure", "diagram", "table") for b in x["blocks"])}
for i, n in enumerate(names):
    t = " ".join(re.findall(r"<a:t>([^<]*)</a:t>", z.read(n).decode("utf8")))
    if any(w in t for w in want) and i not in hidden: keep.append(i)
if not keep: print("ref_figures: no figure slides"); sys.exit(0)
vis = [i for i in range(len(names)) if i not in hidden]
pages = [vis.index(i) + 1 for i in keep]
with tempfile.TemporaryDirectory() as d:
    pdf = existing_pdf or os.path.join(d, os.path.basename(deck)[:-5] + ".pdf")
    if not existing_pdf:
        # Parallel make_aids jobs need separate LibreOffice profiles.
        subprocess.run(["soffice", f"-env:UserInstallation=file://{d}/lo_profile", "--headless", "--convert-to", "pdf", "--outdir", d, deck],
                       capture_output=True, check=True)
    parts = []
    for p_ in pages:
        f = os.path.join(d, f"p{p_}.pdf")
        subprocess.run(["pdfseparate", "-f", str(p_), "-l", str(p_), pdf, f], check=True)
        parts.append(f)
    subprocess.run(["pdfunite"] + parts + [out], check=True)
# tie the PDF to its lesson and fix its date (issues 23, 30; new builds only): IDs, title from the deck's document properties
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdfstamp
core = z.read("docProps/core.xml").decode("utf8")
kw = re.search(r"<cp:keywords>([^<]*)</cp:keywords>", core)
ti = re.search(r"<dc:title>([^<]*)</dc:title>", core)
import html
pdfstamp.stamp(out, html.unescape(kw.group(1)) if kw else None, (html.unescape(ti.group(1)) + " - reference figures") if ti else None)
print("ref_figures:", len(pages), "slide(s)")
