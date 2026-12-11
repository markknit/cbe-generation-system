"""Tests for scripts/deck_batch.py that need no model calls.

Run: venv/bin/python -m unittest scripts/test_deck_batch.py
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck_batch  # noqa: E402


class DropStaleDecksTest(unittest.TestCase):
    """2026-12-09: drop_stale_decks raised IsADirectoryError when a lesson folder already held <deck>_aids/."""

    def _touch(self, d, name):
        p = os.path.join(d, name)
        open(p, "w").close()
        return p

    def test_aids_folder_does_not_crash_and_survives(self):
        with tempfile.TemporaryDirectory() as d:
            cur = self._touch(d, "Bio_2_1_L3_New_Title.pptx")
            self._touch(d, "Bio_2_1_L3_New_Title.layout.json")
            aids = os.path.join(d, "Bio_2_1_L3_New_Title_aids")
            os.mkdir(aids)
            self._touch(aids, "worksheet.docx")
            old_aids = os.path.join(d, "Bio_2_1_L3_Old_Title_aids")
            os.mkdir(old_aids)
            stale = self._touch(d, "Bio_2_1_L3_Old_Title.pptx")
            stale_side = self._touch(d, "Bio_2_1_L3_Old_Title.quizlinks.csv")
            other = self._touch(d, "Bio_2_1_L4_Other.pptx")

            deck_batch.drop_stale_decks({"deck_path": cur, "lesson": 3})

            self.assertTrue(os.path.exists(cur))
            self.assertTrue(os.path.exists(os.path.join(d, "Bio_2_1_L3_New_Title.layout.json")))
            self.assertTrue(os.path.isdir(aids))
            self.assertTrue(os.path.exists(os.path.join(aids, "worksheet.docx")))
            self.assertTrue(os.path.isdir(old_aids))  # folders are never removed by this cleanup
            self.assertFalse(os.path.exists(stale))
            self.assertFalse(os.path.exists(stale_side))
            self.assertTrue(os.path.exists(other))

    def test_missing_deck_is_a_no_op(self):
        with tempfile.TemporaryDirectory() as d:
            deck_batch.drop_stale_decks({"deck_path": os.path.join(d, "X_L1_T.pptx"), "lesson": 1})
            deck_batch.drop_stale_decks({"deck_path": None, "lesson": 1})


class ReviewTruncationRetryTest(unittest.TestCase):
    """2026-12-11: 3 of ~110 Biology reviews stopped at max_tokens=16000 and failed the lesson; now one automatic retry."""

    def _fake_client(self, stop_reason):
        from types import SimpleNamespace as NS
        usage = NS(input_tokens=1000, output_tokens=16000, cache_read_input_tokens=0, cache_creation_input_tokens=0)
        msg = NS(stop_reason=stop_reason, usage=usage, content=[NS(type="text", text='{"major": [], "minor": []}')])
        res = NS(custom_id="k__R-r0", result=NS(type="succeeded", message=msg))
        batches = NS(retrieve=lambda bid: NS(processing_status="ended"), results=lambda bid: [res])
        return NS(messages=NS(batches=batches))

    def _collect(self, stop_reason, job_extra=None):
        st = {"config": {"reviewer_model": "m", "model": "m"},
              "jobs": {"k": {"key": "k", "stage": "R*", "round": 0, "usage": [], **(job_extra or {})}},
              "batches": {"b1": {"label": "review round 0", "state": "in_progress", "engine": "anthropic",
                                  "meta": {"k__R-r0": {"key": "k", "stage": "R", "engine": "anthropic"}}}}}
        saved = (deck_batch.client, deck_batch.save, deck_batch.gd.USAGE_LOG)
        with tempfile.TemporaryDirectory() as d:
            deck_batch.client = lambda: self._fake_client(stop_reason)
            deck_batch.save = lambda run, s: None
            deck_batch.gd.USAGE_LOG = os.path.join(d, "usage.jsonl")
            try:
                deck_batch.collect("t", st)
                log = open(deck_batch.gd.USAGE_LOG).read() if os.path.exists(deck_batch.gd.USAGE_LOG) else ""
            finally:
                deck_batch.client, deck_batch.save, deck_batch.gd.USAGE_LOG = saved
        return st["jobs"]["k"], log

    def test_first_truncation_requeues_review_with_higher_limit_and_logs_cost(self):
        job, log = self._collect("max_tokens")
        self.assertEqual(job["stage"], "R")
        self.assertEqual(job["review_max_tokens"], deck_batch.REVIEW_RETRY_MAX_TOKENS)
        self.assertGreater(deck_batch.REVIEW_RETRY_MAX_TOKENS, deck_batch.REVIEW_MAX_TOKENS)
        self.assertIn("truncated", log)  # the paid, truncated call is in the usage log
        self.assertEqual(job["usage"][0]["step"], "truncated-R0")

    def test_second_truncation_fails(self):
        job, _ = self._collect("max_tokens", {"review_max_tokens": deck_batch.REVIEW_RETRY_MAX_TOKENS})
        self.assertEqual(job["stage"], "failed")
        self.assertIn("max_tokens", job["error"])

    def test_normal_review_goes_to_judge(self):
        job, _ = self._collect("end_turn")
        self.assertEqual(job["stage"], "judge")

    def test_retry_request_uses_the_higher_limit(self):
        saved = (deck_batch.pay_text_of, deck_batch.gd.system_prompt, deck_batch.gd.template_labels)
        deck_batch.pay_text_of = lambda job, tpl: ({}, "")
        deck_batch.gd.system_prompt = lambda: "s"
        deck_batch.gd.template_labels = lambda: {}
        try:
            st = {"config": {"reviewer_model": "m", "model": "m", "reviewer_effort": "high", "cache_ttl": None, "effort": "high"},
                  "jobs": {"a": {"key": "a", "stage": "R", "round": 0, "spec": {}},
                           "b": {"key": "b", "stage": "R", "round": 0, "spec": {}, "review_max_tokens": deck_batch.REVIEW_RETRY_MAX_TOKENS}}}
            reqs, _ = deck_batch.build_requests(st, ["R"])
        finally:
            deck_batch.pay_text_of, deck_batch.gd.system_prompt, deck_batch.gd.template_labels = saved
        limits = {r["custom_id"].split("__")[0]: r["params"]["max_tokens"] for r in reqs}
        self.assertEqual(limits, {"a": deck_batch.REVIEW_MAX_TOKENS, "b": deck_batch.REVIEW_RETRY_MAX_TOKENS})


if __name__ == "__main__":
    unittest.main()
