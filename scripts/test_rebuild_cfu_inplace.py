"""Tests for the CFU refresh used by scripts/rebuild_cfu_decks.py (no model calls, no files).

Reproduces Electrostatics L2 (Grade 10, 2026-12-11): both CFUs were moved by hand in the spec after expand(), and C1's
'minute given back' slide ('Poster: link the rule to the balloons') ended up BEFORE the CFU. Refreshing P1's wording with
collapse() + expand() then made the lesson 81 minutes. The refresh must keep hand-moved CFUs where they are.

Run: python3 -m unittest scripts/test_rebuild_cfu_inplace.py
"""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import cfu_data  # noqa: E402


def cfu(cid, wording):
    return {"id": cid, "deck_status": "BUILD", "teacherCheck": "", "question": f"{cid} question", "options": ["A", "B", "C", "D"],
            "answer": "A", "module": "m", "lessonId": "ARES-L-TEST", "wrong": [{"opt": "B", "code": "M1", "text": "wrong idea"}],
            "ifs": [wording, "second reteach"], "correctNote": "because", "code": "M1", "codeText": "misconception",
            "bigIdea": "charge is conserved", "reasonLooks": ["a reason"], "nextActivity": "next", "when": "w", "phaseTag": "explain"}


def sl(phase, minutes, title, cid=""):
    d = {"phase": phase, "minutes": minutes, "title": title}
    if cid:
        d["cfu_id"] = cid
    return d


SLIDE_MINUTES = 76   # the real spec: 80-minute lesson less 4 minutes of unit map and goals

# Electrostatics L2 as the model authored it (placement slides of 5 minutes), titles and minutes from the spec.
AUTHORED = [sl("predict", 4, "What will the rubbed objects do?"), sl("predict", 3, "BEFORE - Our Predictions"),
            sl("observe", 1, "Set up"), sl("observe", 2, "Watch a trial"), sl("observe", 14, "Test four pairs"),
            sl("observe", 3, "Pool"), sl("observe", 3, "Read cards"), sl("observe", 3, "Build two atoms"),
            sl("observe", 3, "Add up the charges"), sl("explain", 1, "Return to your predictions"),
            sl("explain", 2, "Poster: charge inside an atom"), sl("explain", 5, "CFU", "C2"),
            sl("explain", 6, "Poster: a rule from the test results"), sl("explain", 5, "CFU", "C1"),
            sl("explain", 1, "Poster: link the rule to the balloons"), sl("explain", 2, "Gallery walk"),
            sl("dqb", 3, "DQB notes"), sl("dqb", 2, "DQB vote"), sl("model", 9, "Model revision"), sl("model", 4, "What changed")]


def hand_moved():
    """expand(), then the 2026-12-11 hand move: C2 after 'Add up the charges', C1 after 'Poster: link the rule to the balloons'."""
    spec = {"slides": copy.deepcopy(AUTHORED)}
    cfu_data.expand(spec, [cfu("C1", "old C1 reteach"), cfu("C2", "old C2 reteach")])
    s = spec["slides"]
    idx = {(x.get("cfu") or {}).get("id", "") + str((x.get("cfu") or {}).get("part", "")): i for i, x in enumerate(s)}
    c2, c1 = s[idx["C21"]:idx["C22"] + 1], s[idx["C11"]:idx["C12"] + 1]
    rest = [x for x in s if not x.get("cfu")]
    out = []
    for x in rest:
        if x["title"] == "Return to your predictions":
            out += c2
        out.append(x)
        if x["title"] == "Poster: link the rule to the balloons":
            out += c1
    spec["slides"] = out
    return spec


def layout(spec):
    return [(x["title"], x["phase"], x["minutes"], (x.get("cfu") or {}).get("id")) for x in spec["slides"]]


class RefreshInPlaceTest(unittest.TestCase):
    def test_electrostatics_l2_hand_move_kept(self):
        spec = hand_moved()
        before = layout(spec)
        self.assertEqual(sum(x["minutes"] for x in spec["slides"]), SLIDE_MINUTES)
        ok = cfu_data.refresh_in_place(spec, [cfu("C1", "NEW C1 reteach"), cfu("C2", "NEW C2 reteach")])
        self.assertTrue(ok)
        self.assertEqual(layout(spec), before)                      # same slides, same order, same minutes
        self.assertEqual(sum(x["minutes"] for x in spec["slides"]), SLIDE_MINUTES)
        ifs = {x["cfu"]["id"]: x["notes"]["if_then"] for x in spec["slides"] if (x.get("cfu") or {}).get("part") == 2}
        self.assertIn("NEW C1 reteach", ifs["C1"][0])
        self.assertIn("NEW C2 reteach", ifs["C2"][0])
        self.assertFalse(any("old" in t for v in ifs.values() for t in v))
        ret = {x["cfu"]["id"]: x["cfu"].get("returned") for x in spec["slides"] if (x.get("cfu") or {}).get("part") == 2}
        self.assertEqual(ret["C1"], {"side": "after", "title": "Poster: link the rule to the balloons"})

    def test_idempotent(self):
        spec = hand_moved()
        cfus = [cfu("C1", "NEW"), cfu("C2", "NEW")]
        cfu_data.refresh_in_place(spec, cfus)
        once = copy.deepcopy(spec)
        cfu_data.refresh_in_place(spec, cfus)
        self.assertEqual(spec, once)

    def test_changed_cfu_set_is_refused(self):
        spec = hand_moved()
        before = copy.deepcopy(spec)
        self.assertFalse(cfu_data.refresh_in_place(spec, [cfu("C1", "x"), cfu("C2", "x"), cfu("C3", "x")]))
        held = cfu("C2", "x"); held["deck_status"] = "RESERVE"
        self.assertFalse(cfu_data.refresh_in_place(spec, [cfu("C1", "x"), held]))
        self.assertEqual(spec, before)

    def test_unexpanded_spec_is_refused(self):
        spec = {"slides": copy.deepcopy(AUTHORED)}
        self.assertFalse(cfu_data.refresh_in_place(spec, [cfu("C1", "x"), cfu("C2", "x")]))

    def test_collapse_finds_minute_holder_on_the_other_side(self):
        """The old path no longer adds a minute: collapse() looks on both sides for the slide that holds the given-back minute."""
        spec = hand_moved()
        spec["slides"] = cfu_data.collapse(spec["slides"])
        self.assertEqual(sum(x["minutes"] for x in spec["slides"]), SLIDE_MINUTES)   # old code: 77, so the rebuilt deck was 81 minutes
        link = next(x for x in spec["slides"] if x["title"] == "Poster: link the rule to the balloons")
        self.assertEqual(link["minutes"], 1)


if __name__ == "__main__":
    unittest.main()
