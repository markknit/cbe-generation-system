#!/usr/bin/env python3
"""Tests for the art copy in scripts/package_decks.py (issue 23): exactly the art ids the specs name, fail loudly on a missing final.
Run: python3 scripts/test_package_decks.py"""
import json
import os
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


if __name__ == "__main__":
    unittest.main()
