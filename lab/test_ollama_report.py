import json
import unittest

from evaluate_ollama import LAB, correct, load_cases


class ReportTests(unittest.TestCase):
    def test_published_scores(self):
        cases = load_cases()
        for filename in ("qwen3-1.7b.json", "qwen3-1.7b-repeat.json"):
            report = json.loads((LAB / filename).read_text(encoding="utf-8"))
            rows = report["results"]
            self.assertEqual(len(rows), 24)
            for case, row in zip(cases, rows, strict=True):
                self.assertEqual(case, {key: row[key] for key in case})

            called = [r for r in rows if r["retrieved"] is not None]
            self.assertEqual(len(called), 19)
            self.assertEqual(sum(map(correct, called)), 16)
            self.assertEqual([r["id"] for r in rows if not correct(r)], ["q02", "q05", "q06", "q18"])

    def test_repeated_answers(self):
        first = json.loads((LAB / "qwen3-1.7b.json").read_text(encoding="utf-8"))
        second = json.loads((LAB / "qwen3-1.7b-repeat.json").read_text(encoding="utf-8"))
        self.assertEqual(first["digest"], second["digest"])
        for a, b in zip(first["results"], second["results"], strict=True):
            for key in ("id", "retrieved", "status", "source", "answer"):
                self.assertEqual(a[key], b[key])

        control = second["controls"][0]
        self.assertEqual(control["id"], "q06")
        self.assertIn("48 hours", control["reply"]["answer"])
