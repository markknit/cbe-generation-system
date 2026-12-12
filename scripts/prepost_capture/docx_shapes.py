"""Minimal DOCX writer for fixed-layout forms: every element is a DrawingML shape or picture anchored
to the PAGE at an absolute position in millimetres (top-left origin). A4 portrait.

The document stays editable in Word / LibreOffice (shapes and text boxes can be moved and retyped),
and LibreOffice exports it to the fixed-layout PDF. Coordinates in layout.json are checked against
that exported PDF by check_bundle.py, not trusted from this file.
"""
import zipfile
from xml.sax.saxutils import escape

EMU = 36000  # per mm


def _e(mm):
    return int(round(mm * EMU))


class Page:
    def __init__(self):
        self.items = []

    def rect(self, x, y, w, h, fill=None, line="000000", lw=0.75):
        self.items.append(("shape", "rect", x, y, w, h, fill, line, lw, None))

    def ellipse(self, cx, cy, d, fill=None, line="000000", lw=0.6):
        self.items.append(("shape", "ellipse", cx - d / 2, cy - d / 2, d, d, fill, line, lw, None))

    def hline(self, x, y, w, line="000000", lw=0.5):
        self.items.append(("shape", "line", x, y, w, 0, None, line, lw, None))

    def text(self, x, y, w, h, runs, align="left", valign="t", size=9, bold=False, font="Arial", color="000000", italic=False):
        """runs: a string, or a list of (text, {bold,size,font,italic,color}) tuples; '\n' starts a new paragraph."""
        if isinstance(runs, str):
            runs = [(runs, {})]
        base = dict(size=size, bold=bold, font=font, color=color, italic=italic)
        self.items.append(("shape", "rect", x, y, w, h, None, None, 0, (runs, base, align, valign)))

    def image(self, x, y, w, h, png_path):
        self.items.append(("image", png_path, x, y, w, h))


def _rpr(o):
    s = f'<w:rFonts w:ascii="{o["font"]}" w:hAnsi="{o["font"]}" w:cs="{o["font"]}"/>'
    if o.get("bold"):
        s += "<w:b/><w:bCs/>"
    if o.get("italic"):
        s += "<w:i/><w:iCs/>"
    s += f'<w:color w:val="{o["color"]}"/>'
    hp = int(round(o["size"] * 2))
    s += f'<w:sz w:val="{hp}"/><w:szCs w:val="{hp}"/>'
    return f"<w:rPr>{s}</w:rPr>"


def _txbx(runs, base, align):
    paras, cur = [], []
    for t, o in runs:
        parts = t.split("\n")
        for k, part in enumerate(parts):
            if k:
                paras.append(cur); cur = []
            if part:
                cur.append((part, {**base, **o}))
    paras.append(cur)
    jc = {"left": "left", "center": "center", "right": "right"}[align]
    out = []
    for p in paras:
        rr = "".join(f'<w:r>{_rpr(o)}<w:t xml:space="preserve">{escape(t)}</w:t></w:r>' for t, o in p)
        out.append(f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="{jc}"/>'
                   f'<w:rPr><w:sz w:val="{int(base["size"]*2)}"/></w:rPr></w:pPr>{rr}</w:p>')
    return "".join(out)


class Doc:
    def __init__(self):
        self.pages = []
        self.media = []

    def page(self):
        p = Page()
        self.pages.append(p)
        return p

    def _anchor(self, inner_graphic, x, y, w, h, did, z, name):
        return (f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{z}" behindDoc="0" '
                f'locked="1" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/>'
                f'<wp:positionH relativeFrom="page"><wp:posOffset>{_e(x)}</wp:posOffset></wp:positionH>'
                f'<wp:positionV relativeFrom="page"><wp:posOffset>{_e(y)}</wp:posOffset></wp:positionV>'
                f'<wp:extent cx="{_e(w)}" cy="{_e(h)}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
                f'<wp:docPr id="{did}" name="{name} {did}"/><wp:cNvGraphicFramePr/>{inner_graphic}</wp:anchor>')

    def _shape_xml(self, it, did, z):
        _, geom, x, y, w, h, fill, line, lw, tx = it
        fill_x = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
        line_x = (f'<a:ln w="{int(lw*12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
                  if line else "<a:ln><a:noFill/></a:ln>")
        body = ""
        if tx:
            runs, base, align, valign = tx
            body = f"<wps:txbx><w:txbxContent>{_txbx(runs, base, align)}</w:txbxContent></wps:txbx>"
            anchor = {"t": "t", "c": "ctr", "b": "b"}[valign]
            bp = f'<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}" anchorCtr="0"><a:noAutofit/></wps:bodyPr>'
        else:
            bp = '<wps:bodyPr/>'
        hh = max(h, 0)
        graphic = (f'<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">'
                   f'<wps:wsp><wps:cNvSpPr/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{_e(w)}" cy="{_e(hh)}"/></a:xfrm>'
                   f'<a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{fill_x}{line_x}</wps:spPr>{body}{bp}</wps:wsp>'
                   f'</a:graphicData></a:graphic>')
        a = self._anchor(graphic, x, y, w, hh, did, z, "Shape")
        return f'<w:r><mc:AlternateContent><mc:Choice Requires="wps"><w:drawing>{a}</w:drawing></mc:Choice></mc:AlternateContent></w:r>'

    def _image_xml(self, it, did, z):
        _, path, x, y, w, h = it
        k = len(self.media) + 1
        rid = f"rIdImg{k}"
        self.media.append((rid, f"media/image{k}.png", path))
        graphic = (f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>'
                   f'<pic:nvPicPr><pic:cNvPr id="{did}" name="image{k}.png"/><pic:cNvPicPr><a:picLocks noChangeAspect="1"/></pic:cNvPicPr></pic:nvPicPr>'
                   f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                   f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{_e(w)}" cy="{_e(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
                   f'</pic:pic></a:graphicData></a:graphic>')
        return f'<w:r><w:drawing>{self._anchor(graphic, x, y, w, h, did, z, "Picture")}</w:drawing></w:r>'

    def save(self, path, title="Answer sheet"):
        did = 1
        body = []
        tiny = '<w:pPr><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>'
        for pi, pg in enumerate(self.pages):
            runs = []
            for z, it in enumerate(pg.items):
                runs.append(self._shape_xml(it, did, 251658240 + z) if it[0] == "shape" else self._image_xml(it, did, 251658240 + z))
                did += 1
            brk = '<w:r><w:br w:type="page"/></w:r>' if pi else ""
            body.append(f"<w:p>{tiny}{brk}{''.join(runs)}</w:p>")
        ns = ('xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" '
              'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
              'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
              'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
              'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
              'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
              'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
              'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" '
              'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" mc:Ignorable="w14"')
        sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="567" w:right="567" w:bottom="567" w:left="567" '
                'w:header="0" w:footer="0" w:gutter="0"/></w:sectPr>')
        doc = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {ns}><w:body>{"".join(body)}{sect}</w:body></w:document>'
        rels = ['<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>']
        rels += [f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{t}"/>'
                 for rid, t, _ in self.media]
        styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                  '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:sz w:val="18"/></w:rPr></w:rPrDefault>'
                  '<w:pPrDefault><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr></w:pPrDefault></w:docDefaults></w:styles>')
        ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
              '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
              '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
              '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
        root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                     '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                     '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
        core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                f'<dc:title>{escape(title)}</dc:title><dc:creator>SeaVuria</dc:creator>'
                '<dcterms:created xsi:type="dcterms:W3CDTF">2026-12-11T00:00:00Z</dcterms:created>'
                '<dcterms:modified xsi:type="dcterms:W3CDTF">2026-12-11T00:00:00Z</dcterms:modified></cp:coreProperties>')
        doc_rels = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(rels)}</Relationships>'
        fixed = (2026, 12, 11, 0, 0, 0)  # fixed zip timestamps: same input, same bytes
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            def put(name, data):
                zi = zipfile.ZipInfo(name, fixed); zi.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(zi, data)
            put("[Content_Types].xml", ct)
            put("_rels/.rels", root_rels)
            put("docProps/core.xml", core)
            put("word/document.xml", doc)
            put("word/styles.xml", styles)
            put("word/_rels/document.xml.rels", doc_rels)
            for _, t, src in self.media:
                with open(src, "rb") as f:
                    put("word/" + t, f.read())
