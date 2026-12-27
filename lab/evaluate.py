import json
from pathlib import Path

from desk import search


def evaluate(cases, min_hits):
    hits = correct_skips = answerable = 0
    errors = []

    for case in cases:
        expected = case["expected"]
        found = search(case["question"], min_hits)

        if expected is None:
            correct_skips += found is None
        else:
            answerable += 1
            hits += found == expected

        if found != expected:
            errors.append(f"{case['id']}: expected {expected}, got {found}")

    print(f"min_hits={min_hits}  hit@1={hits}/{answerable}  abstain={correct_skips}/{len(cases) - answerable}  correct={hits + correct_skips}/{len(cases)}")
    for error in errors:
        print(f"  {error}")


if __name__ == "__main__":
    lines = Path(__file__).with_name("cases.jsonl").read_text(encoding="utf-8").splitlines()
    cases = [json.loads(line) for line in lines]
    for threshold in (1, 2):
        evaluate(cases, threshold)
