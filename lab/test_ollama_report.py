import json
import unittest

from desk import ARTICLES, retrieve
from evaluate_ollama import LAB, SUITES, compare, correct, load_cases, model_correct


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

    def test_matching_questions_required(self):
        rows = load_cases()
        with self.assertRaises(ValueError):
            compare(rows, [{**rows[0], "expected": None}, *rows[1:]])

    def test_four_errors_fixed(self):
        old = json.loads((LAB / "qwen3-1.7b.json").read_text())["results"]
        new = json.loads((LAB / "runs/original-after.json").read_text())["results"]
        repeat = json.loads((LAB / "runs/original-after-repeat.json").read_text())["results"]
        changes = compare(old, new)
        self.assertEqual(changes["Fixed"], ["q02", "q05", "q06", "q18"])
        self.assertEqual(changes["Regressed"], [])
        for first, second in zip(new, repeat, strict=True):
            for key in ("id", "status", "answer", "source", "model_status"):
                self.assertEqual(first.get(key), second.get(key))

    def test_report_integrity(self):
        questions = set()
        scores = {"original": (20, 24), "extra": (22, 24), "check": (20, 22), "unseen": (21, 23)}
        for suite in SUITES:
            with self.subTest(suite=suite):
                baseline = "qwen3-1.7b.json" if suite == "original" else f"runs/{suite}-before.json"
                old = json.loads((LAB / baseline).read_text(encoding="utf-8"))
                new = json.loads((LAB / f"runs/{suite}-after.json").read_text(encoding="utf-8"))
                self.assertEqual(old["digest"], new["digest"])
                compare(old["results"], new["results"])
                self.assertEqual(tuple(sum(map(correct, run["results"])) for run in (old, new)), scores[suite])
                cases = load_cases(suite)
                self.assertEqual(len(cases), 24)
                for case, row in zip(cases, new["results"], strict=True):
                    self.assertEqual(case, {key: row[key] for key in case})
                    self.assertNotIn(case["question"], questions)
                    questions.add(case["question"])
                    self.assertEqual(row["retrieved"], retrieve(case["question"]))
                    self.assertEqual("model_status" in row, row["retrieved"] is not None)
                    if row["status"] == "answered":
                        self.assertEqual(row["source"], row["retrieved"])
                        self.assertEqual(row["answer"], ARTICLES[row["source"]])
                    else:
                        self.assertIsNone(row["source"])
                    if row.get("missing"):
                        self.assertEqual(row["model_status"], "answered")
                        self.assertEqual(row["status"], "handoff")
                    elif row["retrieved"]:
                        self.assertEqual(model_correct(row), correct(row))
