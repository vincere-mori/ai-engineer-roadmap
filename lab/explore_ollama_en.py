# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import json
    from pathlib import Path

    import marimo as mo
    return (Path, json, mo)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Comparing two versions of a support assistant

    Compare two versions of a support assistant using saved Qwen3 replies. Start with First pass. What does each mistake cost, and which questions got worse? For the locker example, choose Original and look up q18. You won’t need Ollama.

    In `marimo edit`, replace `return None` in each of the three exercises. Run the function cell to update the check below it. You can open a hint without revealing the solution.
    """)
    return


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
def _(Path, dataset, datasets, json):
    def read_run(name):
        path = Path(__file__).parent / name
        return json.loads(path.read_text(encoding="utf-8"))["results"]

    before, after = [read_run(name) for name in datasets[dataset.value]]
    return (after, before)


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
def _(mo):
    penalty = mo.ui.slider(1, 10, value=3, label="Cost of a wrong answer", show_value=True)
    penalty
    return (penalty,)


@app.cell(hide_code=True)
def _(after, before, mo, penalty, summarize):
    summary = [
        {"Version": "Before", **summarize(before, penalty.value)},
        {"Version": "After", **summarize(after, penalty.value)},
    ]
    mo.ui.table(summary, selection=None, pagination=False)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 1. Price one decision

    Use the provided `correct(row)` to check the status and source. A correct decision costs 0, including a necessary `handoff`. Charge 1 for an unnecessary handoff and `penalty` for a wrong reply with status `answered`.
    """)
    return


@app.cell
def _():
    def decision_cost(row, penalty):
        return None
    return (decision_cost,)


@app.cell(hide_code=True)
def _(after, before, decision_cost, mo, penalty, summarize):
    def check_decision_cost():
        price = penalty.value
        cases = [
            (None, "handoff", None, 0),
            ("locker", "handoff", None, 1),
            ("locker", "answered", "locker", 0),
            ("locker", "answered", "returns", 5),
            (None, "answered", "locker", 5),
        ]
        for expected, status, source, cost in cases:
            row = {"expected": expected, "status": status, "source": source}
            value = decision_cost(row, 5)
            if value is None:
                return 'Replace `return None` and run the function cell.'
            if value != cost:
                return f"At penalty 5, {row} should cost {cost}. Got {value}."
        totals = []
        for rows in (before, after):
            total = sum(decision_cost(row, price) for row in rows)
            if total != summarize(rows, price)["Cost"]:
                return "The total differs from the table. Does your penalty follow the slider?"
            totals.append(total)
        return f"Correct. At a penalty of {price}, the cost was {totals[0]} before and {totals[1]} after."

    try:
        feedback_decision_cost = check_decision_cost()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_decision_cost = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_decision_cost)
    return (feedback_decision_cost,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Suppose the help center has no answer. If the assistant hands the question to support, what would you charge?
        """),
        "Show solution": mo.md(r"""
        ```python
        def decision_cost(row, penalty):
            if correct(row):
                return 0
            if row["status"] == "handoff":
                return 1
            return penalty
        ```

        Two handoffs can have different costs. Checking correctness first distinguishes the necessary one from the extra one.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Inspect a single question

    Choose a question ID below. A dash in the search column means the question never reached the model. Switch to Original to compare q06 and q18.
    """)
    return


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
def _(after, before, compare, mo):
    pairs = compare(before, after)
    _ids = [row["ID"] for row in pairs]
    _first = next((row["ID"] for row in pairs if row["Outcome"] != "Both correct"), _ids[0])
    case = mo.ui.dropdown(_ids, value=_first, label="Question")
    case
    return (case, pairs)


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
def _(mo):
    show_all = mo.ui.checkbox(label="Include questions both versions got right")
    show_all
    return (show_all,)


@app.cell(hide_code=True)
def _(mo, pairs, show_all):
    _rows = [
        {key: row[key] for key in ("ID", "Outcome", "Question", "Expected")}
        for row in pairs if show_all.value or row["Outcome"] != "Both correct"
    ]
    mo.ui.table(_rows, selection=None, page_size=6) if _rows else mo.md("Both versions got every question right.")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 2. Which answers got worse?

    The two exports can arrive in different orders. They contain the same unique `id` values. Use `correct(row)` to return a list of IDs that went from correct to wrong, in the order they appeared in the first export.
    """)
    return


@app.cell
def _():
    def regression_ids(old, new):
        return None
    return (regression_ids,)


@app.cell(hide_code=True)
def _(after, before, compare, mo, regression_ids):
    def check_regression_ids():
        good = {"expected": "locker", "status": "answered", "source": "locker"}
        bad = {"expected": "locker", "status": "handoff", "source": None}
        old = [dict(good, id="z"), dict(bad, id="b"), dict(good, id="a"), dict(bad, id="c")]
        new = [dict(bad, id="a"), dict(bad, id="z"), dict(bad, id="c"), dict(good, id="b")]
        result = regression_ids(old, new)
        if result is None:
            return 'Replace `return None` and run the function cell.'
        if result != ["z", "a"]:
            return "Expected z, a. Question b improved and both versions missed c. Check IDs and order."
        if regression_ids(old, old) != []:
            return "A run compared with itself should return an empty list."
        found = regression_ids(before, after[::-1])
        expected = [p["ID"] for p in compare(before, after) if p["Outcome"] == "Regression"]
        if found != expected:
            return "The shuffled export gave a different result from the table. Check how you match IDs."
        if not found:
            return "Correct. No regressions here. Try First pass."
        return "Correct. Look up these questions in the table: " + ", ".join(found)

    try:
        feedback_regression_ids = check_regression_ids()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_regression_ids = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_regression_ids)
    return (feedback_regression_ids,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Imagine the second list in reverse. How would you find the same question quickly? Try a dictionary keyed by `id`.
        """),
        "Show solution": mo.md(r"""
        ```python
        def regression_ids(old, new):
            by_id = {row["id"]: row for row in new}
            return [
                row["id"] for row in old
                if correct(row) and not correct(by_id[row["id"]])
            ]
        ```

        The dictionary handles lookups. Iterating over the first export preserves its order. Two wrong decisions don’t count as a regression.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 3. Which articles need a closer look?

    Build a dictionary mapping each retrieved article to its number of wrong replies in the new run. Count only incorrect `answered` rows. Group by `retrieved`, skip missing articles and ignore handoffs. Use `correct(row)`.
    """)
    return


@app.cell
def _():
    def review_queue(rows):
        return None
    return (review_queue,)


@app.cell(hide_code=True)
def _(after, mo, review_queue, summarize):
    def check_review_queue():
        miss = {"retrieved": "locker", "source": "returns", "expected": None, "status": "answered"}
        rows = [
            miss, miss.copy(), dict(miss, retrieved="address"),
            dict(miss, retrieved=None), dict(miss, expected="returns"),
            dict(miss, status="handoff", source=None, expected="locker"),
        ]
        result = review_queue(rows)
        if result is None:
            return 'Replace `return None` and run the function cell.'
        if result != {"locker": 2, "address": 1}:
            return "Expected two errors for locker and one for address. Check retrieved, repeated errors and extra handoffs."
        if review_queue([]) != {}:
            return "An empty run should give an empty dictionary."
        queue = review_queue(after)
        for article in {row["retrieved"] for row in after} | set(queue):
            group = [row for row in after if row["retrieved"] == article]
            errors = summarize(group, 1)["Wrong answers"] if article and group else 0
            if queue.get(article) != (errors or None):
                return f"Check the error count for article {article}."
        if not queue:
            return "Correct. The queue is empty. Try First pass to inspect some errors."
        return f"Correct. Review these articles in the new run: {queue}."

    try:
        feedback_review_queue = check_review_queue()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_review_queue = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_review_queue)
    return (feedback_review_queue,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        The model cites `source`, which can differ from `retrieved`. Try `dict.get(key, 0)` when counting the first error for an article.
        """),
        "Show solution": mo.md(r"""
        ```python
        def review_queue(rows):
            counts = {}
            for row in rows:
                article = row["retrieved"]
                if article and row["status"] == "answered" and not correct(row):
                    counts[article] = counts.get(article, 0) + 1
            return counts
        ```

        Use this count to pick replies to review. An article may be accurate even if the assistant misunderstood the question.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Compare First pass with After review on the same 24 questions. The revised filter checks for details about printing and delivery that the first version missed. The improved score measures progress on familiar questions. Set aside new ones before you make another change.

    **[Return to the exercise in chapter 3](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/03_evals.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
