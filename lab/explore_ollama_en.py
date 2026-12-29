# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    from collections import Counter
    from math import ceil

    import json
    from pathlib import Path

    import marimo as mo
    return (Counter, ceil, Path, json, mo)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Comparing two versions of a support assistant

    Compare two versions of a support assistant using saved Qwen3 replies. Start with First pass. What does each mistake cost, and which questions got worse? For the locker example, choose Original and look up q18. You won’t need Ollama.

    In exercises 4-6, fit passages into a token budget, measure latency and decide whether to start a pilot.

    In molab or `marimo edit`, replace `return None` with your code and press `Ctrl+Enter`. The check below the function updates automatically. Hints and solutions open separately.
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
    return (after, before, read_run)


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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A pilot for the support team

    Exercise 4 stands alone. Exercise 6 uses the function from exercise 5.
    """)
    return


@app.cell(hide_code=True)
def _():
    def run_check(test):
        try:
            message = test()
        except OSError as error:
            return f"Could not read the saved runs. Check your connection and retry. {error}"
        except (TypeError, ValueError, IndexError, KeyError, AttributeError, NameError, ZeroDivisionError, NotImplementedError) as error:
            return f"Check your inputs and return type. {type(error).__name__}: {error}"
        return message if message is not None else "Replace `return None` and run the function cell."
    return (run_check,)


@app.cell(hide_code=True)
def _(Counter, correct, datasets, read_run):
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


    def load_runs():
        old, new = [], []
        for original, revised in datasets.values():
            if revised.endswith("-after.json"):
                old.extend(read_run(original))
                new.extend(read_run(revised))
        return old, new
    return (load_runs, outcome, review)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 4. Will the exception fit?

    You have 80 tokens left. The return policy takes 60, the headphones exception another 30. A standalone passage farther down the list costs 20. What reaches the model?

    Visit the IDs in `ranked` in order. Each entry in `chunks` maps an ID to `(token_count, required_next_id)`. A value of `None` ends the chain.

    Take the whole chain or skip it. If a passage is missing or the chain won’t fit, try the next candidate. Return a list of IDs in insertion order. Count a shared passage once. For cycles, stop before visiting the same ID twice.

    [Chapter 4](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/04_retrieval.md#will-the-exception-fit)
    """)
    return


@app.cell
def _():
    def pack_context(ranked, chunks, budget):
        return None
    return (pack_context,)


@app.cell(hide_code=True)
def _(mo, pack_context, run_check):
    def check_pack_context():
        chunks = {"A": (60, "B"), "B": (30, None), "C": (20, None)}
        result = pack_context(["A", "C"], chunks, 80)
        if result is None:
            return None
        if result != ["C"]:
            return f"A needs B. With 80 tokens only C fits. Got {result}."
        if pack_context(["A", "C"], chunks, 90) != ["A", "B"]:
            return "A and B cost exactly 90 tokens. Check the budget boundary."
        shared = {"A": (50, "B"), "B": (20, None), "C": (10, "B")}
        if pack_context(["A", "A", "C", "B"], shared, 80) != ["A", "B", "C"]:
            return "A and C both need B. How many times did you charge for B?"
        missing = {"A": (10, "B"), "B": (10, "gone"), "C": (20, None)}
        if pack_context(["missing", "A", "C"], missing, 20) != ["C"]:
            return "The last link is missing. All 20 tokens should still be available for C."
        class Cycle(dict):
            reads = 0

            def __getitem__(self, key):
                self.reads += 1
                if self.reads > 100:
                    raise ValueError("The chain loops. Stop at a repeated ID.")
                return super().__getitem__(key)

            def get(self, key, default=None):
                return self[key] if key in self else default

        cycle = Cycle({"A": (3, "B"), "B": (2, "C"), "C": (4, "B")})
        if pack_context(["A", "B"], cycle, 9) != ["A", "B", "C"]:
            return "The chain A, B, C leads back to B. Stop before the second B."
        if pack_context(["A", "B"], cycle, 6) != ["B", "C"]:
            return "A did not fit. Start again at B. There is room for B and C."
        return "Correct. Each rule keeps its exception, even when two rules share one."

    feedback_pack_context = run_check(check_pack_context)
    mo.md(feedback_pack_context)
    return (feedback_pack_context,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Build a temporary list and stop at a visited ID so a cycle cannot hang the notebook. When is it safe to spend the tokens?
        """),
        "Show solution": mo.md(r"""
        ```python
        def pack_context(ranked, chunks, budget):
            result = []
            used = set()
            for start in ranked:
                group = []
                visited = set()
                cost = 0
                key = start
                while key is not None and key not in used and key not in visited:
                    if key not in chunks:
                        break
                    visited.add(key)
                    group.append(key)
                    size, key = chunks[key]
                    cost += size
                else:
                    if cost <= budget:
                        result.extend(group)
                        used.update(group)
                        budget -= cost
            return result
        ```

        With 80 tokens only the third passage fits. With 90 the policy and its exception fit. If that third passage only lists opening hours, should the assistant answer a return question? Test that decision separately.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 5. How long did the customer wait?

    The first attempt took 50 ms, the retry another 80. The log contains the first row twice. What will the p95 chart show?

    `attempts` is a list or generator of `(request_id, attempt_number, ms)` in any order. Attempts run sequentially. Each retry includes the preceding wait.

    Count identical records once. Raise `ValueError` if the log is empty, attempt numbers have gaps or start anywhere other than 1, or a single attempt has conflicting times.

    Sum durations per request. In the sorted list of `n` totals, return the value at position `ceil(0.95 * n)` counting from one. The notebook already imports `ceil`.

    [Chapter 7](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/07_serving.md#latency-after-retries)
    """)
    return


@app.cell
def _():
    def request_p95(attempts):
        return None
    return (request_p95,)


@app.cell(hide_code=True)
def _(mo, request_p95, run_check):
    def check_request_p95():
        attempts = [("a", 2, 80), ("b", 1, 110), ("a", 1, 50), ("a", 1, 50)]
        result = request_p95(attempts)
        if result is None:
            return None
        if result != 130:
            return f"Request a took 50 ms and then 80 ms. The 50 ms row was logged twice. Expected 130, got {result}."
        rows = [(i, 1, i) for i in range(1, 21)]
        if request_p95(rows) != 19 or request_p95(iter(rows)) != 19:
            return "For 20 requests use position 19. Try both a list and a single-pass iterator."
        if request_p95(rows + [(2, 2, 80)]) != 20:
            return "A retry changed the time for request 2. There are still 20 requests."
        if request_p95(rows + [(21, 1, 81)]) != 20:
            return "Now there are 21 requests. Round the rank up."
        for broken in ([], [("a", 2, 5)], [("a", 1, 2), ("a", 3, 1)],
                       [("a", 1, 3), ("a", 1, 4)], [("a", 0, 8)]):
            try:
                request_p95(broken)
            except ValueError:
                continue
            return f"Expected ValueError for {broken}. Check attempt numbers and conflicting times."
        return "Correct. Duplicate rows leave p95 unchanged and retries count toward the customer’s wait."

    feedback_request_p95 = run_check(check_request_p95)
    mo.md(feedback_request_p95)
    return (feedback_request_p95,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Group first by request ID, then by attempt number. Twenty requests and twenty-one log rows can give different p95 ranks.
        """),
        "Show solution": mo.md(r"""
        ```python
        def request_p95(attempts):
            requests = {}
            for key, number, ms in attempts:
                parts = requests.setdefault(key, {})
                if number in parts and parts[number] != ms:
                    raise ValueError((key, number))
                parts[number] = ms

            if not requests:
                raise ValueError("No requests")

            times = []
            for key, parts in requests.items():
                if min(parts) != 1 or max(parts) != len(parts):
                    raise ValueError(key)
                times.append(sum(parts.values()))
            times.sort()
            return times[ceil(0.95 * len(times)) - 1]
        ```

        The customer waited 130 ms. Add a slow retry to one of twenty requests. How could the maximum rise by a second while p95 goes up by only a millisecond?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 6. Can we start a pilot?

    Support wants total loss to fall without any topic getting worse. The service team sets a p95 limit. Does the revision qualify at 2500 ms? What about 2400?

    `load_runs()` returns two lists of answers for all 96 questions. The dataset and penalty controls above have no effect here.

    1. Call `review(before, after)` to match questions and labels by ID. It returns transition counts and a list of regression IDs. Let `ValueError` propagate for inconsistent pairs.
    2. Use `outcome(row)` to score each answer. A `correct` decision costs 0, a `miss` costs 1 and a `wrong` answer costs 3. Group by `expected`, keeping `None` as its own topic.
    3. Use your `request_p95` on the new version. Each row contains an `id` and the full duration `ms` for a single attempt. A value equal to `limit_ms` passes.

    Return `(old_loss, new_loss, p95, sorted_regression_ids, allow_pilot)`. Only set the last field to `True` when all conditions hold.

    [Chapter 8](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/08_optimization.md#can-we-start-a-pilot)
    """)
    return


@app.cell
def _():
    def release(before, after, limit_ms):
        return None
    return (release,)


@app.cell(hide_code=True)
def _(load_runs, mo, release, request_p95, run_check):
    def check_release():
        if request_p95([("x", 1, 30)]) is None:
            return "Finish request_p95 in exercise 5 first."
        row = {"id": "x", "expected": None, "question": "?", "ms": 30,
               "status": "handoff", "source": None}
        wrong = dict(row, status="answered", source="locker")
        result = release([wrong], [row], 30)
        if result is None:
            return None
        if result != (3, 0, 30, [], True):
            return f"Topic None. A correct handoff fixed a wrong answer and p95 equals the limit. Got {result}."
        if release([row], [row], 30)[-1]:
            return "Loss stayed flat. The pilot requires a strict decrease."
        old, new = load_runs()
        result = release(old, new[::-1], 2500)
        expected = (19, 3, 2487.56, ["c02", "c08", "u04"], True)
        if result != expected:
            return f"Across 96 questions expected {expected}, got {result}. Match by ID and check the weights 0, 1 and 3."
        if release(old, new, 2400) != (*expected[:-1], False):
            return "At 2400 ms only the pilot decision should change."
        for broken in (new[:-1], new + new[:1], [dict(new[0], expected=None)] + new[1:],
                       [dict(new[0], question="changed")] + new[1:]):
            try:
                release(old, broken, 2500)
            except ValueError:
                continue
            return "An ID is missing or repeated, or the label or question changed. Run review before scoring."
        locker = next(r for r in new if r["expected"] == "locker" and r["status"] == "answered")
        locker.update(status="handoff", source=None)
        if release(old, new, 2500)[-1]:
            return "Total loss fell, but locker got worse. Compare losses for every expected value."
        return "Correct. Loss fell from 19 to 3 on 96 questions. At 2487.56 ms the pilot clears 2500 ms but misses 2400 ms."

    feedback_release = run_check(check_release)
    mo.md(feedback_release)
    return (feedback_release,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Suppose ten address questions improved but the assistant did worse on locker codes. What would you see in the total and in the breakdown by topic?
        """),
        "Show solution": mo.md(r"""
        ```python
        def release(before, after, limit_ms):
            _, regressions = review(before, after)
            costs = {"correct": 0, "miss": 1, "wrong": 3}

            def losses(rows):
                totals = {}
                for row in rows:
                    topic = row["expected"]
                    totals[topic] = totals.get(topic, 0) + costs[outcome(row)]
                return totals

            old, new = losses(before), losses(after)
            previous, current = sum(old.values()), sum(new.values())
            p95 = request_p95((row["id"], 1, row["ms"]) for row in after)
            ok = (
                current < previous
                and p95 <= limit_ms
                and all(new[topic] <= cost for topic, cost in old.items())
            )
            return previous, current, p95, sorted(regressions), ok
        ```

        Try `release(*load_runs(), 2500)`. Why didn’t the regressions on `c02`, `c08` and `u04` block the pilot? These questions were also used for tuning.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **[Read the three replies that got worse](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/review.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
