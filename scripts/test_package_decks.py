#!/usr/bin/env python3
"""Tests for the art copy in scripts/package_decks.py (issue 23): exactly the art ids the specs name, fail loudly on a missing final.
Run: python3 scripts/test_package_decks.py"""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import package_decks as pk  # noqa: E402


def spec(hero, *ills, other=()):
    blocks = [{"type": "illustration", "items": [i, "prompt text"]} for i in ills] + [{"type": "bullets", "items": list(other)}]
    return {"hero": {"art_id": hero} if hero else {}, "slides": [{"blocks": blocks}]}


class ArtCopy(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.art, self.micro = os.path.join(self.t, "art"), os.path.join(self.t, "micro")
        os.makedirs(os.path.join(self.art, "final")); os.makedirs(os.path.join(self.micro, "final"))
        for n in ("hero_a", "scene_b", "scene_c", "unused_d"):
            open(os.path.join(self.art, "final", n + ".png"), "wb").write(b"png")
        open(os.path.join(self.micro, "final", "micro_leaf.jpg"), "wb").write(b"jpg")

    def write(self, name, obj):
        p = os.path.join(self.t, name); json.dump(obj, open(p, "w")); return p

    def test_exact_ids_named(self):
        s1 = self.write("L1.spec.json", spec("hero_a", "scene_b", other=["scene_c"]))   # scene_c only as bullet text: not an art id
        s2 = self.write("L2.spec.json", spec("hero_a", "micro_leaf"))
        dest = os.path.join(self.t, "out", "art")
        ids = pk.copy_art([s1, s2], dest, self.art, self.micro)
        self.assertEqual(ids, ["hero_a", "micro_leaf", "scene_b"])
        self.assertEqual(sorted(os.listdir(dest)), ["hero_a.png", "micro_leaf.jpg", "scene_b.png"])

    def test_missing_final_fails(self):
        s1 = self.write("L1.spec.json", spec("hero_a", "not_drawn", "micro_absent"))
        with self.assertRaises(SystemExit) as cm:
            pk.copy_art([s1], os.path.join(self.t, "out2", "art"), self.art, self.micro)
        self.assertIn("micro_absent", str(cm.exception)); self.assertIn("not_drawn", str(cm.exception))
        self.assertFalse(os.path.exists(os.path.join(self.t, "out2")))   # nothing half-copied

    def test_no_art(self):
        s1 = self.write("L1.spec.json", spec(None))
        self.assertEqual(pk.copy_art([s1], os.path.join(self.t, "out3", "art"), self.art, self.micro), [])


class PrePostLookup(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        for d in ("Physics_Moments_and_Equilibrium_v1", "Physics_Moments_and_Equilibrium_v2", "Physics_Electrostatics_v1", "Physics_Electrostatics_v3"):
            os.makedirs(os.path.join(self.t, d))

    def test_alias_moments(self):   # lesson data says 'Moments of Equilibrium'; P1's folder says 'Moments_and_Equilibrium'
        self.assertEqual(os.path.basename(pk.latest_prepost("Physics", "Moments of Equilibrium", self.t)), "Physics_Moments_and_Equilibrium_v2")

    def test_plain_name_highest_version(self):
        self.assertEqual(os.path.basename(pk.latest_prepost("Physics", "Electrostatics", self.t)), "Physics_Electrostatics_v3")

    def test_missing(self):
        self.assertIsNone(pk.latest_prepost("Physics", "Pressure", self.t))

    def test_alias_on_repo_folders(self):   # the real P1 folder is found
        d = pk.latest_prepost("Physics", "Moments of Equilibrium")
        self.assertIsNotNone(d)
        self.assertTrue(os.path.basename(d).startswith("Physics_Moments_and_Equilibrium_v"))

class TwoTags(unittest.TestCase):   # --also-tag: the Grade 10 package takes the pilot units from the pilot folders (P0 2026-12-12)
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.a, self.b = os.path.join(self.t, "presentations_x"), os.path.join(self.t, "presentations_y")
        for r, sub in ((self.a, "Biology/SS1.2_Chemicals_of_Life"), (self.b, "Biology/SS2.1_Plant_Nutrition"), (self.b, "Physics/SS1.1_Pressure")):
            os.makedirs(os.path.join(r, "Grade10", sub))
        open(os.path.join(self.b, "Grade10", "Physics", "SS1.1_Pressure", "SHA256SUMS"), "w").write("")

    def roots(self, *rs):
        return [(r, r + "_specs") for r in rs]

    def test_distinct_units(self):
        self.assertEqual(pk.duplicate_substrands(self.roots(self.a, self.b)), [])

    def test_same_unit_under_two_tags(self):
        os.makedirs(os.path.join(self.a, "Grade10", "Physics", "SS1.1_Pressure"))
        self.assertEqual(pk.duplicate_substrands(self.roots(self.a, self.b)), ["Physics/SS1.1_Pressure"])

    def test_one_tag(self):
        self.assertEqual(pk.duplicate_substrands(self.roots(self.a)), [])



class ReviewPackage(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.v2 = self.root / "data/outputs/v2"
        self.unit = Path("Maths/SS1.2_Indices_and_Logarithms")
        self.dest = self.root / "package" / self.unit
        self.plans = self.v2 / self.unit
        self.data_path = self.plans / "Indices_data.json"
        self.data = {"META": {"subject": "Mathematics", "substrand_name": "Indices and Logarithms",
                              "unitId": "ARES-U-00000001"}}
        self.prepost = self.root / "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3"
        self.pilot = self.root / "data/cfu_pilot_2026-12-06"

    def write(self, path, value="fixture"):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)
        return path

    def test_copies_p1_materials_with_keys_in_teacher_folders(self):
        unit = {**self.data["META"], "unit": "Indices and Logarithms", "cfus": [{}]}
        self.write(self.pilot / "substrands/math_1_2.json", json.dumps(unit))
        for suffix in ("pdf", "docx"):
            self.write(self.root / "data/outputs/credits" / f"Mathematics_Credits.{suffix}")
        for name in ("Indices_CBE_LessonSequence", "Indices_FinalExplanation_TeacherKey"):
            self.write(self.plans / f"{name}.docx")
            self.write(self.v2 / "PDF" / self.unit / f"{name}.pdf")
        for name in ("Core_QuestionBooklet", "Core_AnswerSheet", "TeacherGuide_Core",
                     "TeacherGuide", "Essential_QuestionBooklet", "BuildLog"):
            self.write(self.prepost / f"Indices_PrePost_{name}_v3.docx")
        self.write(self.plans / "quiz/Indices_L1_QuickCheck.pptx")
        self.write(self.plans / "quiz/Indices_L1_AnswerKey.docx")
        self.write(self.v2 / "PDF" / self.unit / "quiz/Indices_L1_AnswerKey.pdf")
        cfu = "Mathematics_Indices_and_Logarithms_CFUs.docx"
        self.write(self.pilot / "outputs" / cfu)
        gaps = []
        review = pk.ReviewInputs(self.root, None, False, gaps)
        review.unit(self.dest, self.unit.parts[0], self.unit.parts[1], self.data_path, self.data)
        self.assertEqual(gaps, [])
        self.assertEqual(
            {p.relative_to(self.dest).as_posix() for p in self.dest.rglob("*") if p.is_file()},
            {"CFU/Teacher_only/" + cfu,
             "Quick_Checks/Indices_L1_QuickCheck.pptx",
             "Quick_Checks/Teacher_only/Indices_L1_AnswerKey.docx",
             "Quick_Checks/Teacher_only/Indices_L1_AnswerKey.pdf",
             "Pre_Post_Tests/Indices_PrePost_Core_AnswerSheet_v3.docx",
             "Pre_Post_Tests/Indices_PrePost_Core_QuestionBooklet_v3.docx",
             "Pre_Post_Tests/Teacher_only/Indices_PrePost_TeacherGuide_Core_v3.docx",
             "Lesson_plans/Indices_CBE_LessonSequence.docx",
             "Lesson_plans/Indices_CBE_LessonSequence.pdf",
             "Lesson_plans/Teacher_only/Indices_FinalExplanation_TeacherKey.docx",
             "Lesson_plans/Teacher_only/Indices_FinalExplanation_TeacherKey.pdf"})
        self.assertTrue((self.dest.parent / "Credits.docx").is_file())
        self.assertTrue((self.dest.parent / "Credits.pdf").is_file())

    def test_credits_placeholder_only_in_dry_run(self):
        gaps = []
        dry = pk.ReviewInputs(self.root, None, True, gaps)
        dry.credits(self.dest.parent)
        self.assertEqual(gaps, [])
        self.assertIn(str(self.root / "data/outputs/credits/Mathematics_Credits.pdf"),
                      (self.dest.parent / "PENDING_P1.txt").read_text())
        strict = pk.ReviewInputs(self.root, None, False, gaps)
        strict.credits(self.root / "other/Maths")
        self.assertEqual(len(gaps), 2)
        self.assertFalse((self.root / "other").exists())


if __name__ == "__main__":
    unittest.main()
