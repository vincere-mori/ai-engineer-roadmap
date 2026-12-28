import argparse
import json
from math import ceil
from pathlib import Path
from statistics import median
from time import perf_counter
from urllib.request import urlopen

from ask import ask, generate
from desk import ARTICLES, retrieve

LAB = Path(__file__).parent
SUITES = {
    "original": ("cases.jsonl", "ollama_cases.jsonl"),
    "extra": ("extra_cases.jsonl",),
    "check": ("check_cases.jsonl",),
    "unseen": ("unseen_cases.jsonl",),
}


def api(path):
    with urlopen("http://127.0.0.1:11434/api/" + path, timeout=10) as response:
        return json.load(response)


def load_cases(suite="original"):
    cases = []
    for filename in SUITES[suite]:
        lines = (LAB / filename).read_text(encoding="utf-8").splitlines()
        cases.extend(json.loads(line) for line in lines)
    return cases


def run(model, suite):
    models = {item["name"]: item for item in api("tags")["models"]}
    if model not in models:
        raise SystemExit(f"Install a local model first: ollama pull {model}")
    info = models[model]
    cases = load_cases(suite)
    ask(cases[0]["question"], model)
    runtime = next(m for m in api("ps")["models"] if m["digest"] == info["digest"])

    results = []
    for case in cases:
        article = retrieve(case["question"])
        start = perf_counter()
        reply = ask(case["question"], model)
        ms = round((perf_counter() - start) * 1000, 2)
        results.append({**case, "retrieved": article, **reply, "ms": ms})
        print(case["id"], reply["status"], reply["answer"], flush=True)

    controls = []
    for row in results:
        if row["expected"] and row["retrieved"] is None:
            article = ARTICLES[row["expected"]]
            reply = generate(row["question"], row["expected"], model)
            controls.append({"id": row["id"], "article": article, "reply": reply})
            print("Reference article:", row["id"], reply)

    return {
        "suite": suite,
        "mode": "scope_and_evidence",
        "model": model,
        "digest": info["digest"],
        "quantization": info["details"]["quantization_level"],
        "ollama": api("version")["version"],
        "vram_bytes": runtime["size_vram"],
        "context_length": runtime.get("context_length"),
        "controls": controls,
        "results": results,
    }


def correct(row):
    if row["expected"] is None:
        return row["status"] == "handoff" and row["source"] is None
    return row["status"] == "answered" and row["source"] == row["expected"]


def compare(before, after):
    changes = {"Fixed": [], "Regressed": [], "Still wrong": []}
    for old, new in zip(before, after, strict=True):
        if any(old[key] != new[key] for key in ("id", "question", "expected")):
            raise ValueError("Reports must use the same cases, labels and order")
        if not correct(old):
            changes["Fixed" if correct(new) else "Still wrong"].append(new["id"])
        elif not correct(new):
            changes["Regressed"].append(new["id"])
    return changes


def model_correct(row):
    status = row.get("model_status", row["status"])
    source = row["retrieved"] if status == "answered" else None
    return correct({**row, "status": status, "source": source})


def summarize(rows):
    called = [r for r in rows if r["retrieved"] is not None]
    for label, group in [
        ("All decisions", rows),
        ("Assistant with model call", called),
        ("Answerable", [r for r in rows if r["expected"] is not None]),
        ("Should hand off", [r for r in rows if r["expected"] is None]),
        ("Missing fact in retrieved article", [r for r in called if r["expected"] is None]),
    ]:
        if group:
            n = sum(map(correct, group))
            print(f"{label}: {n}/{len(group)} ({n / len(group):.1%})")

    if called:
        print(f"Model before checks: {sum(map(model_correct, called))}/{len(called)}")
        print("Blocked by evidence check:", ", ".join(r["id"] for r in called if r.get("missing")) or "-")
    times = sorted(r["ms"] for r in called)
    if times:
        p95 = times[ceil(0.95 * len(times)) - 1]
        print(f"Warm calls: median={median(times):.1f} ms, p95={p95:.1f} ms")
    print("Review:", ", ".join(r["id"] for r in rows if not correct(r)) or "no routing errors")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="qwen3:1.7b")
    parser.add_argument("--suite", choices=SUITES, default="original")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--output", type=Path)
    mode.add_argument("--replay", type=Path)
    mode.add_argument("--compare", nargs=2, type=Path, metavar=("BEFORE", "AFTER"))
    args = parser.parse_args()

    if args.compare:
        before, after = [json.loads(path.read_text(encoding="utf-8"))["results"] for path in args.compare]
        changes = compare(before, after)
        for label, rows in [("Before", before), ("After", after)]:
            print(label)
            summarize(rows)
        for label, ids in changes.items():
            print(f"{label}: {', '.join(ids) or '-'}")
        raise SystemExit
    elif args.replay:
        report = json.loads(args.replay.read_text(encoding="utf-8"))
    else:
        report = run(args.model, args.suite)
        if args.output:
            args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    summarize(report["results"])
