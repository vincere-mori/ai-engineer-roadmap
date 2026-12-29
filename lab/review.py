"""Compare support decisions from the saved Ollama runs, without a model server."""

import json
from collections import Counter

from evaluate_ollama import LAB, SUITES, correct


def outcome(row):
    if row["status"] not in ("answered", "handoff"):
        raise ValueError(f"Unknown status for {row['id']}")
    if row["status"] == "handoff" and row["source"] is not None:
        raise ValueError(f"Unexpected source for {row['id']}")
    if correct(row):
        return "correct"
    return "miss" if row["status"] == "handoff" else "wrong"


def index_by_id(rows):
    index = {row["id"]: row for row in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate question ID")
    return index


def review(before, after):
    old, new = index_by_id(before), index_by_id(after)
    if not old or old.keys() != new.keys():
        raise ValueError("Expected the same nonempty set of IDs")
    changes = Counter()
    regressions = []
    for key, row in old.items():
        candidate = new[key]
        if any(row[field] != candidate[field] for field in ("question", "expected")):
            raise ValueError(f"Changed example: {key}")
        a, b = outcome(row), outcome(candidate)
        changes[a, b] += 1
        if a == "correct" and b != "correct":
            regressions.append(key)
    return changes, regressions


def summary(rows, wrong_cost):
    counts = Counter(map(outcome, rows))
    loss = counts["miss"] + wrong_cost * counts["wrong"]
    return counts["correct"], counts["miss"], counts["wrong"], loss


def load_runs():
    old, new = [], []
    for suite in SUITES:
        filename = "qwen3-1.7b.json" if suite == "original" else f"runs/{suite}-before.json"
        old.extend(json.loads((LAB / filename).read_text(encoding="utf-8"))["results"])
        new.extend(json.loads((LAB / f"runs/{suite}-after.json").read_text(encoding="utf-8"))["results"])
    return old, new


def main():
    old, new = load_runs()
    changes, regressions = review(old, new)
    print("before -> after")
    for (a, b), count in sorted(changes.items()):
        print(f"  {a} -> {b}: {count}")
    print("regressions:", ", ".join(regressions))
    for row in new:
        if row["id"] in regressions:
            print(f"  {row['id']} expected={row['expected']} retrieved={row['retrieved']} "
                  f"model={row.get('model_status')} final={row['status']}")

    print("correct, unnecessary handoffs, wrong answers, loss")
    for price in (1, 3, 10):
        print(f"  wrong_cost={price}  before={summary(old, price)}  after={summary(new, price)}")

    for source in sorted({row["expected"] for row in old if row["expected"]}):
        a = [row for row in old if row["expected"] == source]
        b = [row for row in new if row["expected"] == source]
        print(f"  {source}: {sum(map(correct, a))} -> {sum(map(correct, b))} of {len(a)}")


if __name__ == "__main__":
    main()
