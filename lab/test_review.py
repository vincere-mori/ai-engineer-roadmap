import unittest

from review import load_runs, review, summary


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old, cls.new = load_runs()

    def test_matched_by_id(self):
        changes, regressions = review(self.old, self.new[::-1])
        self.assertEqual(changes, {
            ("correct", "correct"): 80,
            ("miss", "correct"): 10,
            ("wrong", "correct"): 3,
            ("correct", "miss"): 3,
        })
        self.assertCountEqual(regressions, ["c02", "c08", "u04"])
        for row in self.new:
            if row["id"] in regressions:
                self.assertEqual(row["retrieved"], row["expected"])
                self.assertEqual(row["model_status"], "handoff")

    def test_cost_of_an_unsupported_answer(self):
        self.assertEqual(summary(self.old, 3), (83, 10, 3, 19))
        self.assertEqual(summary(self.new, 3), (93, 3, 0, 3))

    def test_incompatible_samples(self):
        for rows in [self.new[1:], self.new + self.new[:1],
                     [{**self.new[0], "expected": "damage"}, *self.new[1:]],
                     [{**self.new[0], "question": "Changed"}, *self.new[1:]]]:
            with self.assertRaises(ValueError):
                review(self.old, rows)

    def test_invalid_status_is_not_a_handoff(self):
        with self.assertRaises(ValueError):
            summary([{**self.new[0], "status": "timeout"}], 3)
