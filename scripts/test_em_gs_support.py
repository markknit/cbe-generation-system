#!/usr/bin/env python3
"""Tests for Essential Mathematics / General Science support (P0 brief 20261213T002501Z, stage 1). No model call.
Run: python3 scripts/test_em_gs_support.py   (python-docx needed for the StudentMaterials test)"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
import stamp_ids  # noqa: E402
import package_decks as pk  # noqa: E402

V2 = os.path.join(ROOT, "data", "outputs", "v2")


class MathsRules(unittest.TestCase):
    def test_exact_subjects(self):
        import generate_deck as gd
        for s in ("Mathematics", "Essential Mathematics", "Core Mathematics"):
            self.assertTrue(gd.is_maths(s), s)
        for s in ("Biology", "General Science", "Physics", "Mathematical Physics", "math", "", None):
            self.assertFalse(gd.is_maths(s), s)

    def test_payload_gets_rules_for_em_not_gs(self):
        import generate_deck as gd
        meta = lambda subj: {"META": {"subject": subj}}
        # the payload line in generate_deck: rules present exactly when is_maths(META.subject)
        src = open(os.path.join(ROOT, "src", "generate_deck.py")).read()
        self.assertIn('if is_maths(data["META"].get("subject")) else {}', src)
        self.assertNotIn('.lower().startswith("math")', src)
        self.assertTrue(gd.is_maths(meta("Essential Mathematics")["META"]["subject"]))

    def test_js_bw_set_matches_python(self):
        import generate_deck as gd
        js = open(os.path.join(ROOT, "generators", "presentations", "build_deck.js")).read()
        m = re.search(r"const MATHS_SUBJECTS = new Set\(\[([^\]]*)\]\)", js)
        self.assertIsNotNone(m)
        self.assertEqual(set(re.findall(r"'([^']+)'", m.group(1))), gd.MATHS_SUBJECTS)
        self.assertNotIn("/^math/i", js)


class LessonDataLookup(unittest.TestCase):
    COLLIDE = ["SS1.1_Real_Numbers", "SS2.1_Similarity_and_Enlargement", "SS3.1_Statistics_I", "SS3.2_Probability_I"]

    def test_subject_of(self):
        self.assertEqual(stamp_ids.subject_of("Maths"), "Mathematics")
        self.assertEqual(stamp_ids.subject_of("Essential_Mathematics"), "Essential Mathematics")
        self.assertEqual(stamp_ids.subject_of("Essential Mathematics"), "Essential Mathematics")
        self.assertEqual(stamp_ids.subject_of("General_Science"), "General Science")
        self.assertEqual(stamp_ids.subject_of("Physics"), "Physics")

    @unittest.skipUnless(os.path.isdir(os.path.join(V2, "Essential_Mathematics")), "no lesson data")
    def test_four_colliding_folders(self):
        for sub in self.COLLIDE:
            em = stamp_ids.data_for("Essential Mathematics", sub)
            em2 = stamp_ids.data_for("Essential_Mathematics", sub)
            ma = stamp_ids.data_for("Maths", sub)
            ma2 = stamp_ids.data_for("Mathematics", sub)
            self.assertIsNotNone(em, sub); self.assertIsNotNone(ma, sub)
            self.assertEqual(em, em2); self.assertEqual(ma, ma2)
            self.assertNotEqual(em, ma)
            self.assertEqual(json.load(open(em))["META"]["subject"], "Essential Mathematics")
            self.assertEqual(json.load(open(ma))["META"]["subject"], "Mathematics")

    def test_deck_batch_keys_differ(self):
        import deck_batch as db
        em = os.path.join(V2, "Essential_Mathematics", "SS1.1_Real_Numbers", "x_data.json")
        ma = os.path.join(V2, "Maths", "SS1.1_Real_Numbers", "y_data.json")
        ph = os.path.join(V2, "Physics", "SS1.2_Mechanical_Properties_of_Materials", "z_data.json")
        self.assertNotEqual(db.jkey(em, 3), db.jkey(ma, 3))
        self.assertEqual(db.jkey(ma, 3), "SS1.1_Real_Numbers_L3")            # existing runs keep their keys
        self.assertEqual(db.jkey(ph, 1), "SS1.2_Mechanical_Properties_of_Materials_L1")
        self.assertEqual(db.jkey(em, 3), "EM-SS1.1_Real_Numbers_L3")
        gs = os.path.join(V2, "General_Science", "SS3.4_Magnetism_and_Electromagnetic_Induction", "g_data.json")
        self.assertLessEqual(len(db.cid(db.jkey(gs, 15), "B-r2")), 64)
        self.assertTrue(db.cid(db.jkey(gs, 15), "B-r2").endswith("__B-r2"))   # not cut by the 64-character limit


class PrePostLookup(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        for d in ("Essential_Mathematics_Indices_v2", "Essential_Mathematics_Indices_v3", "General_Science_The_Cell_v2",
                  "Physics_Moments_and_Equilibrium_v1", "Biology_Cell_Structure_v4"):
            os.makedirs(os.path.join(self.t, d))

    def test_subject_with_spaces(self):
        self.assertEqual(os.path.basename(pk.latest_prepost("Essential Mathematics", "Indices", self.t)), "Essential_Mathematics_Indices_v3")
        self.assertEqual(os.path.basename(pk.latest_prepost("General Science", "The Cell", self.t)), "General_Science_The_Cell_v2")

    def test_existing_subjects_unchanged(self):
        self.assertEqual(os.path.basename(pk.latest_prepost("Biology", "Cell Structure", self.t)), "Biology_Cell_Structure_v4")
        self.assertEqual(os.path.basename(pk.latest_prepost("Physics", "Moments of Equilibrium", self.t)), "Physics_Moments_and_Equilibrium_v1")
        self.assertIsNone(pk.latest_prepost("General Science", "Waves", self.t))


@unittest.skipUnless(os.path.isdir(os.path.join(V2, "General_Science")), "no lesson data")
class PlansOnly(unittest.TestCase):
    def test_units_from_lesson_data(self):
        units = pk.plans_only_units(["General Science"])
        subs = [u[1] for u in units]
        self.assertTrue(all(u[0] == "General Science" for u in units))
        self.assertEqual(len(subs), len(set(subs)))
        self.assertIn("SS3.3_Waves", subs)
        units2 = pk.plans_only_units(["General_Science"], packaged={("General Science", "SS3.3_Waves")})
        self.assertNotIn("SS3.3_Waves", [u[1] for u in units2])
        self.assertEqual(len(units2), len(units) - 1)

    def test_unit_docs_writes_plans_and_prepost(self):
        out = tempfile.mkdtemp()
        subj, sub, p, d = next(u for u in pk.plans_only_units(["General Science"]) if u[1] == "SS1.2_The_Cell")
        gaps = []
        pk.unit_docs(os.path.join(out, subj, sub), subj, sub, p, d, gaps)
        self.assertEqual(gaps, [])
        self.assertTrue(os.listdir(os.path.join(out, subj, sub, "Lesson_plans")))
        pp = os.listdir(os.path.join(out, subj, sub, "PrePost_Exam"))
        self.assertTrue(pp and not any("BuildLog" in f for f in pp))

    def test_cli_plans_only_with_no_decks(self):
        out = tempfile.mkdtemp()
        r = subprocess.run([sys.executable, os.path.join(HERE, "package_decks.py"), "--tag", "no_such_tag_for_test", "--out", out,
                            "--no-pdf", "--plans-only", "General Science"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("plans only: General Science/SS3.3_Waves", r.stdout)
        self.assertTrue(os.path.isdir(os.path.join(out, "General Science", "SS3.3_Waves", "Lesson_plans")))
        self.assertFalse(os.path.exists(os.path.join(out, "General Science", "SS3.3_Waves", "Presentations")))
        self.assertIn("no decks yet", open(os.path.join(out, "README.txt")).read())


class StudentMaterials(unittest.TestCase):
    def setUp(self):
        try:
            import docx  # noqa: F401
        except ImportError:
            self.skipTest("python-docx not installed")
        import docx
        self.t = tempfile.mkdtemp()
        doc = docx.Document()
        doc.add_heading("Unit — Student Materials", 0)
        doc.add_heading("IX1 — First sheet", 1); doc.add_paragraph("Write the base.")
        doc.add_heading("IX2 — Second sheet", 1); doc.add_paragraph("Fill the table.")
        tb = doc.add_table(rows=2, cols=2); tb.cell(0, 0).text = "Power"; tb.cell(0, 1).text = "Value"
        doc.save(os.path.join(self.t, "X_StudentMaterials.docx"))
        self.data = os.path.join(self.t, "X_data.json")

    def test_sections_named_by_lesson(self):
        import make_aids as ma
        got = ma.student_materials(self.data, {"number": 2, "overview": "Students use IX2 and the IX2 table."})
        self.assertEqual([g["code"] for g in got], ["IX2"])
        self.assertIn("Fill the table.", got[0]["text"]); self.assertIn("Power | Value", got[0]["text"])
        self.assertEqual(ma.student_materials(self.data, {"number": 3, "overview": "IX3 only"}), [])

    def test_prompt_rule_only_em_gs(self):
        import make_aids as ma
        self.assertIn("P1 STUDENT MATERIALS", ma.system_for("Essential Mathematics"))
        self.assertIn("P1 STUDENT MATERIALS", ma.system_for("General Science"))
        for s in ("Physics", "Mathematics", "Biology", "Chemistry"):
            self.assertNotIn("P1 STUDENT MATERIALS", ma.system_for(s))
            self.assertEqual(ma.system_for(s), ma.SYSTEM_TMPL.format(subject=ma.SUBJECT_NAME.get(s, s)))


if __name__ == "__main__":
    unittest.main()
