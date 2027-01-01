# 8. Choosing a model

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/08_optimization.md)

> **Exercise** / [Compare cost per resolved request](#the-cost-of-a-resolution)

A cheap model can make support more expensive if most customers still need an agent. To estimate the cost of an automated resolution, count what you spent on every attempt, including unsuccessful ones, then divide by the number of cases solved without an operator.

## The cost of a resolution

Each model handled 1,000 cases, with exactly one request per case in this example. The costs are illustrative.

| Model | Total spend | Resolved without an operator |
| --- | ---: | ---: |
| A | 600 RUB | 300 |
| B | 900 RUB | 750 |

Which model costs less per request? Would you pick the same one if you paid attention to cost per resolution?

Now 200 customers ask B one follow-up each, at 0.90 RUB per extra request. B still resolves the same number of cases. What does each resolution cost now?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

A customer sends one request and ends up calling support. Which count goes up, total requests or cases resolved by the assistant?

</details>

<details>
<summary><strong>Check the two rates</strong></summary>
<p></p>

A costs 0.60 RUB per request and B costs 0.90. Per resolution, A costs `600 / 300 = 2` RUB and B costs `900 / 750 = 1.20` RUB.

Decide what counts as a resolution before the experiment. If the customer asks twice and still needs an agent, I'd count both attempts as costs and give the system no credit for resolving the issue.

The follow-ups cost another `200 * 0.90 = 180` RUB. B now costs `1080 / 750 = 1.44` RUB per resolution.

</details>

## Can we start a pilot?

Support will accept a pilot only if total loss drops and no topic gets worse. The service team also sets a p95 limit. Does the revision qualify at 2,500 ms? What about 2,400?

**[Solve in Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb#scrollTo=release-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm) / exercise 6 `release`

<details>
<summary><strong>Implement <code>release</code> and run the tests</strong></summary>
<p></p>

Implement `release(before, after, limit_ms)` using the [96 saved questions](review.md). Use `old, new = load_runs()` for the full dataset. Locally, import `load_runs` from `review` first. Score decisions in loss points.

1. Call `review(before, after)` from [review.py](../../lab/review.py). It checks that questions and labels match by ID, then returns transition counts and regression IDs. Incomplete or inconsistent pairs must raise `ValueError`.
2. Use `outcome(row)` to price each decision. A `correct` decision costs 0, a `miss` costs 1 and a `wrong` answer costs 3. Group by `expected`, keeping `None` as its own group.
3. Compute [p95 for the revision](07_serving.md#latency-after-retries). Each row already contains the total `ms`, so count it as one attempt. A time equal to the limit passes.

Return `(old_loss, new_loss, p95, regression_ids, allow_pilot)`. Sort the list of regression IDs in ascending order. The last field is `True` only if all conditions hold.

To [work locally](notebooks.md#coding-exercises), edit [lab/practice.py](../../lab/practice.py) and run this from the project root.

```bash
python lab/check_practice.py Release
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Suppose ten address questions improved but the assistant did worse on locker codes. What would you see in the total and in the breakdown by topic?

</details>

<details>
<summary><strong>Check the code and interpret the result</strong></summary>
<p></p>

![The measured p95 stays at 2,487.56 ms. It meets a 2,500 ms limit and exceeds a 2,400 ms limit.](../../assets/limit.en.svg)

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

Loss fell from 19 to 3 and p95 was 2,487.56 ms. The first limit passes and the second fails. Show support `c02`, `c08` and `u04`. Why didn't those regressions block the pilot? [Read the old answer to u04](review.md#read-three-conversations) before trusting the metric. These questions were also used for tuning.

</details>

</details>

<details>
<summary><strong>Your project</strong> / Compare two prompts</summary>
<p></p>

Take the [questions you set aside](03_evals.md) and compare a short instruction with a version that includes borderline examples. Draw the examples from a different set. Keep the model and handbook fixed. Record resolution rate, p95 latency and total cost.

For an API, price input and output tokens separately at the rates on the test date. Include idle time on rented machines. For a laptop experiment, wall time and peak memory may be enough.

</details>

## Choose the next experiment

| Failure you observed | What to try |
| --- | --- |
| Replies quote an expired policy | Check document versions in the index |
| Two intent labels keep getting confused | Review their definitions and compare F1 for each class |
| The model runs out of memory | Try a shorter context or quantization, then measure quality again |
| A receipt photo contains a reference number | Compare OCR and a multimodal model on exact field matches |

<a name="lora"></a>

<details>
<summary><strong>When would I try LoRA?</strong></summary>
<p></p>

Once the labels are stable and you have enough examples of a recurring mistake, freeze the base weights and train a small adapter. Keep the training settings. Compare it with the best prompt on the same held-out examples, including easy cases the original already got right.

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [PEFT LoRA](https://huggingface.co/docs/peft/en/package_reference/lora)
- [vLLM](https://docs.vllm.ai/en/latest/)
- [Multimodal chat templates](https://huggingface.co/docs/transformers/en/chat_templating_multimodal)

</details>

<details>
<summary><strong>Code review</strong> / What do retries do to your budget?</summary>
<p></p>

Of 100 tickets, A resolved 80 with 100 initial calls and 20 retries, at 2 RUB per call. B resolved 90 with 100 calls at 2.90 RUB each and no retries. Agents handled the rest.

Which version costs less per automated resolution? At what price per human conversation do the total costs tie? Which version would you pick at 6 RUB per conversation?

<details>
<summary><strong>Check the numbers</strong></summary>
<p></p>

A costs `120 * 2 / 80 = 3` RUB per resolution. B costs about 3.22 RUB. At a human cost of `x`, compare `240 + 20 * x` with `290 + 10 * x`. They tie at 5 RUB, with 340 RUB in total. At 6 RUB, B costs 350 RUB against 360 for A. Count every retry in spend and only distinct resolved ticket IDs in the denominator.

</details>

</details>

---

**[Chapter 9. Portfolio and interviews](09_portfolio.md)**

[Back](07_serving.md) / [All chapters](../../README.en.md#curriculum)
