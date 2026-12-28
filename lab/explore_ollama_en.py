# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import json
    from pathlib import Path

    import marimo as mo
    return (Path, json, mo)


@app.cell
def _(mo):
    mo.md(r"""
    # Comparing two versions of a support assistant

    Start with First pass. Both versions scored 21/24 on the same questions. Move the slider to see which version you would keep. The notebook reads saved Qwen3 replies and makes no calls to Ollama.
    """)
    return


@app.cell
def _(mo):
    datasets = {
        "Original": ("qwen3-1.7b.json", "runs/original-after.json"),
        "Paraphrases": ("runs/extra-before.json", "runs/extra-after.json"),
        "Hard cases": ("runs/check-before.json", "runs/check-after.json"),
        "After review": ("runs/unseen-before.json", "runs/unseen-after.json"),
        "First pass": ("runs/unseen-before.json", "runs/unseen-first.json"),
    }
    dataset = mo.ui.radio(list(datasets), value="First pass", inline=False, label="Question set")
    dataset
    return (dataset, datasets)


@app.cell
def _(Path, dataset, datasets, json):
    def read_run(name):
        path = Path(__file__).parent / name
        return json.loads(path.read_text(encoding="utf-8"))["results"]

    before, after = [read_run(name) for name in datasets[dataset.value]]
    return (after, before)


@app.cell
def _(mo):
    mo.md(r"""
    ## What does a mistake cost?

    An unnecessary handoff costs one point. A wrong answer might cost more. Use the slider to see how the totals change.

    A decision counts as correct when the status and source match the expected result. Read the answer separately. A reply can cite the right article and still get a number wrong.
    """)
    return


@app.cell
def _():
    def correct(row):
        if row["expected"] is None:
            return row["status"] == "handoff" and row["source"] is None
        return row["status"] == "answered" and row["source"] == row["expected"]
    return (correct,)


@app.cell
def _(correct):
    def summarize(rows, penalty):
        answered = [row for row in rows if row["status"] == "answered"]
        wrong = sum(not correct(row) for row in answered)
        hits = sum(correct(row) for row in rows)
        refusals = len(rows) - hits - wrong
        return {
            "Correct": f"{hits}/{len(rows)}",
            "Accuracy": f"{hits / len(rows):.1%}",
            "Extra handoffs": refusals,
            "Wrong answers": wrong,
            "Cost": refusals + penalty * wrong,
        }
    return (summarize,)


@app.cell
def _(mo):
    penalty = mo.ui.slider(1, 10, value=3, label="Cost of a wrong answer", show_value=True)
    penalty
    return (penalty,)


@app.cell
def _(after, before, mo, penalty, summarize):
    summary = [
        {"Version": "Before", **summarize(before, penalty.value)},
        {"Version": "After", **summarize(after, penalty.value)},
    ]
    mo.ui.table(summary, selection=None, pagination=False)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Inspect a single question

    Choose a question ID below. A dash in the search column means the question never reached the model. Switch to Original to compare q06 and q18.
    """)
    return


@app.cell
def _(correct):
    def compare(before, after):
        pairs = []
        for old, new in zip(before, after, strict=True):
            if any(old[k] != new[k] for k in ("id", "question", "expected")):
                raise ValueError("Questions and reference labels must match across runs")
            outcome = {
                (True, True): "Both correct",
                (False, True): "Fixed",
                (True, False): "Regression",
                (False, False): "Both wrong",
            }
            pairs.append({
                "ID": old["id"],
                "Outcome": outcome[correct(old), correct(new)],
                "Question": old["question"],
                "Expected": old["expected"] or "handoff",
                "Search before": old["retrieved"] or "-",
                "Before": old["answer"],
                "Search after": new["retrieved"] or "-",
                "After": new["answer"],
                "Model": new.get("model_status", "-"),
                "Filter": new.get("missing", "-"),
            })
        return pairs
    return (compare,)


@app.cell
def _(after, before, compare, mo):
    pairs = compare(before, after)
    _ids = [row["ID"] for row in pairs]
    _first = next((row["ID"] for row in pairs if row["Outcome"] != "Both correct"), _ids[0])
    case = mo.ui.dropdown(_ids, value=_first, label="Question")
    case
    return (case, pairs)


@app.cell
def _(case, mo, pairs):
    _row = next(row for row in pairs if row["ID"] == case.value)
    mo.md(f"""
    **{_row["Question"]}**

    {_row["Outcome"]}. Expected `{_row["Expected"]}`.

    | Version | Search | Answer |
    | --- | --- | --- |
    | Before | {_row["Search before"]} | {_row["Before"]} |
    | After | {_row["Search after"]} | {_row["After"]} |

    Model decision `{_row["Model"]}`. Missing detail `{_row["Filter"]}`.
    """)
    return


@app.cell
def _(mo):
    show_all = mo.ui.checkbox(label="Include questions both versions got right")
    show_all
    return (show_all,)


@app.cell
def _(mo, pairs, show_all):
    _rows = [
        {key: row[key] for key in ("ID", "Outcome", "Question", "Expected")}
        for row in pairs if show_all.value or row["Outcome"] != "Both correct"
    ]
    mo.ui.table(_rows, selection=None, page_size=6) if _rows else mo.md("Both versions got every question right.")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Compare First pass with After review on the same 24 questions. The revised filter checks for details about printing and delivery that the first version missed. The improved score measures progress on familiar questions. Set aside new ones before you make another change.

    **[Return to the exercise in chapter 3](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/03_evals.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
