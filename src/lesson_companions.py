"""Read lesson-specific activity directions and keys from P1 companion files."""

import glob
import json
import os
import re


def material_sections(data_path, lesson, suffix):
    """Read the companion sections whose lesson codes appear in the lesson data."""
    fs = sorted(glob.glob(os.path.join(os.path.dirname(data_path), f"*_{suffix}.docx")))
    if not fs: return []
    import docx
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    doc = docx.Document(fs[0]); secs, cur = [], None
    for el in doc.element.body.iterchildren():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "p":
            p = Paragraph(el, doc)
            if p.style.name == "Heading 1":
                cur = {"heading": p.text.strip(), "lines": []}; secs.append(cur); continue
            if cur is not None and p.text.strip(): cur["lines"].append(p.text.strip())
        elif tag == "tbl" and cur is not None:
            for row in Table(el, doc).rows:
                cells = []
                for c in row.cells:
                    if not cells or cells[-1] != c.text.strip(): cells.append(c.text.strip())
                cur["lines"].append(" | ".join(cells))
    codes = set(re.findall(r"\b[A-Z]{1,4}\d{1,2}\b", json.dumps(lesson, ensure_ascii=False)))
    out = []
    for sct in secs:
        m = re.match(r"([A-Z]{1,4}\d{1,2})\b", sct["heading"])
        if m and m.group(1) in codes:
            out.append({"code": m.group(1), "heading": sct["heading"], "text": "\n".join(sct["lines"])})
    return out


def student_materials(data_path, lesson):
    return material_sections(data_path, lesson, "StudentMaterials")


def review_materials(data_path, lesson, include_assessment=False):
    materials = {
        "student_materials": student_materials(data_path, lesson),
        "materials_teacher_key": material_sections(data_path, lesson, "MaterialsTeacherKey"),
    }
    if include_assessment:
        materials["assessment_materials"] = material_sections(data_path, lesson, "AssessmentMaterials")
    return materials
