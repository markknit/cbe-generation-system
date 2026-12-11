"""Tests for check_render.check_strokes (RO2): a figure label crossed by a drawn line or outline. No LibreOffice needed.

Run: venv/bin/python -m unittest scripts/test_check_render.py
"""
import os
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_render  # noqa: E402

E = 914400


def line(x, y, w, h, colour="1F77B4", flipv=False):
    fv = ' flipV="1"' if flipv else ""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="Shape"/></p:nvSpPr><p:spPr><a:xfrm{fv}>'
            f'<a:off x="{int(x * E)}" y="{int(y * E)}"/><a:ext cx="{int(w * E)}" cy="{int(h * E)}"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            f'<a:noFill/><a:ln w="28575"><a:solidFill><a:srgbClr val="{colour}"/></a:solidFill></a:ln></p:spPr></p:sp>')


def ellipse(x, y, d):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="3" name="Shape"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{int(x * E)}" y="{int(y * E)}"/><a:ext cx="{int(d * E)}" cy="{int(d * E)}"/></a:xfrm>'
            f'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom><a:ln w="28575"><a:solidFill><a:srgbClr val="1A1A1A"/></a:solidFill></a:ln></p:spPr></p:sp>')


def label(x, y, w, h, text):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="4" name="Text"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{int(x * E)}" y="{int(y * E)}"/><a:ext cx="{int(w * E)}" cy="{int(h * E)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln></a:ln></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"></a:bodyPr>'
            f'<a:p><a:pPr algn="ctr"/><a:r><a:rPr lang="en-US" sz="1600" b="1"/><a:t>{text}</a:t></a:r></a:p></p:txBody></p:sp>')


def deck(dirpath, shapes):
    p = os.path.join(dirpath, "t.pptx")
    with zipfile.ZipFile(p, "w") as z:
        z.writestr("ppt/slides/slide1.xml", '<p:sld><p:cSld><p:spTree>' + "".join(shapes) + "</p:spTree></p:cSld></p:sld>")
    return p


class CheckStrokesTest(unittest.TestCase):
    def run_on(self, shapes):
        with tempfile.TemporaryDirectory() as d:
            return check_render.check_strokes(deck(d, shapes))

    def test_vertical_support_line_through_label(self):   # phys_1_5 L4: 'Amina (A), 40 kg' across a support line
        self.assertEqual(self.run_on([label(5, 2, 2, 0.3, "Amina (A), 40 kg"), line(6, 1.5, 0, 1.5)]), [(1, "Amina (A), 40 kg")])

    def test_circle_outline_through_label(self):          # 'Log fulcrum (pivot)' across the pivot circle
        self.assertEqual(self.run_on([label(5, 2, 2, 0.3, "Log fulcrum (pivot)"), ellipse(5.8, 1.9, 1.0)]), [(1, "Log fulcrum (pivot)")])

    def test_clear_label_passes(self):
        self.assertEqual(self.run_on([label(5, 2, 2, 0.3, "1 m"), line(5, 2.6, 2, 0)]), [])

    def test_leader_line_ending_at_label_passes(self):    # a leader line starts at the label's edge by design
        self.assertEqual(self.run_on([label(5, 2, 1.2, 0.3, "nucleus"), line(5.95, 2.15, 1.0, 0.6)]), [])

    def test_light_grid_line_passes(self):                # text over a faint graph grid stays readable
        self.assertEqual(self.run_on([label(5, 2, 2, 0.3, "Elite runner"), line(6, 1, 0, 3, colour="D9D9D9")]), [])


if __name__ == "__main__":
    unittest.main()
