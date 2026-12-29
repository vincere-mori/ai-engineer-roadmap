"""Run from the repository root with python lab/check_practice.py Context."""

import unittest

from practice import pack_context, release, request_p95
from review import load_runs


class Context(unittest.TestCase):
    def test_skip_the_whole_rule_if_the_exception_does_not_fit(self):
        chunks = {"A": (60, "B"), "B": (30, None), "C": (20, None)}
        self.assertEqual(pack_context(["A", "C"], chunks, 80), ["C"])
        self.assertEqual(pack_context(["A", "C"], chunks, 90), ["A", "B"])

    def test_shared_exception_costs_once(self):
        chunks = {"A": (50, "B"), "B": (20, None), "C": (10, "B")}
        self.assertEqual(pack_context(["A", "A", "C", "B"], chunks, 80), ["A", "B", "C"])

    def test_missing_reference_does_not_spend_the_budget(self):
        chunks = {"A": (10, "B"), "B": (10, "gone"), "C": (20, None)}
        self.assertEqual(pack_context(["missing", "A", "C"], chunks, 20), ["C"])

    def test_cycle_and_chain(self):
        chunks = {"A": (3, "B"), "B": (2, "C"), "C": (4, "B")}
        self.assertEqual(pack_context(["A", "B"], chunks, 9), ["A", "B", "C"])
        self.assertEqual(pack_context(["A", "B"], chunks, 6), ["B", "C"])


class Latency(unittest.TestCase):
    def test_retries_and_duplicates(self):
        rows = [("a", 2, 80), ("b", 1, 110), ("a", 1, 50), ("a", 1, 50)]
        self.assertEqual(request_p95(rows), 130)

    def test_nearest_rank_after_grouping(self):
        rows = [(i, 1, i) for i in range(1, 21)]
        self.assertEqual(request_p95(rows), 19)
        self.assertEqual(request_p95(rows + [(2, 2, 80)]), 20)
        self.assertEqual(request_p95(rows + [(21, 1, 81)]), 20)

    def test_missing_or_conflicting_attempt(self):
        for rows in [[], [("a", 2, 5)], [("a", 1, 2), ("a", 3, 1)],
                     [("a", 1, 3), ("a", 1, 4)], [("a", 0, 8)]]:
            with self.assertRaises(ValueError):
                request_p95(rows)


class Release(unittest.TestCase):
    def test_saved_runs_and_latency_limit(self):
        old, new = load_runs()
        self.assertEqual(release(old, new[::-1], 2500),
                         (19, 3, 2487.56, ["c02", "c08", "u04"], True))
        self.assertFalse(release(old, new, 2400)[-1])

    def test_bad_pairing(self):
        old, new = load_runs()
        for broken in [new[:-1], new + new[:1], [dict(new[0], expected=None)] + new[1:],
                       [dict(new[0], question="changed")] + new[1:]]:
            with self.assertRaises(ValueError):
                release(old, broken, 2500)

    def test_lower_total_can_hide_a_worse_topic(self):
        old, new = load_runs()
        row = next(r for r in new if r["expected"] == "locker" and r["status"] == "answered")
        row.update(status="handoff", source=None)
        self.assertFalse(release(old, new, 2500)[-1])

    def test_strict_gain_and_inclusive_deadline(self):
        row = {"id": "x", "expected": None, "question": "?", "ms": 30,
               "status": "handoff", "source": None}
        wrong = dict(row, status="answered", source="locker")
        self.assertEqual(release([wrong], [row], 30), (3, 0, 30, [], True))
        self.assertFalse(release([row], [row], 30)[-1])


if __name__ == "__main__":
    unittest.main(verbosity=2, failfast=True)
