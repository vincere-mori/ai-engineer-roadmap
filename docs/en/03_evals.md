# 3. Evaluating replies

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/03_evals.md)

> **Exercise** / [Choose between two versions tied on accuracy](#what-does-a-mistake-cost)

Both versions of our assistant got 21 of the same 24 questions right. If we only kept the accuracy score, we'd have no way to choose between them.

## What does a mistake cost?

An extra handoff sends a customer to support when the handbook had an answer. A wrong answer gives advice without the right source. Count an extra handoff as one point and a wrong answer as three. Lower cost wins.

| Version | Correct | Extra handoffs | Wrong answers |
| --- | ---: | ---: | ---: |
| [Original](../../lab/runs/unseen-before.json) | 21/24 | 3 | 0 |
| [First revision](../../lab/runs/unseen-first.json) | 21/24 | 1 | 2 |

Which version would you keep? Try it on paper or open **First pass** in the [notebook](../../lab/ollama.en.ipynb).

At what price for a wrong answer would the two versions tie? Keep the price of an unnecessary handoff at one point.

In **[Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb)**, change `penalty` and rerun the cell. In [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm) or [local marimo](notebooks.md#running-the-code), move the slider instead.

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Price each kind of mistake separately. How many times does support have to answer a question, and how often does it also have to correct a bad promise?

</details>

<details>
<summary><strong>Compare costs and inspect the changed replies</strong></summary>
<p></p>

![Both versions got 21 of 24 right. They tie with equal costs. At three points per wrong answer, losses are 3 and 7.](../../assets/loss.en.svg)

The original loses 3 points. The revision loses `1 + 2 * 3 = 7`. I'd keep the original at those prices. At one point per wrong answer, the two versions tie again.

Inspect `u12` and `u18`. The revision answered questions about delivery and printing details missing from the handbook. The next filter change brought the score to [23/24](../../lab/runs/unseen-after.json). Switch to **After review** to see it. These questions have now influenced the design.

</details>

## What the score tells you

The test checks status and source. A reply saying “24 hours” and citing `locker` could still pass. Read the text separately and check every number against the article.

Across [all 96 questions](../../lab/README.en.md#ollama-results), the system improved from 83 to 93 correct decisions. The 96.9% figure includes the search code, the model and the filter after tuning on those examples. Some questions never reached the model. To measure how well the system handles unfamiliar requests, set aside fresh ones.

<details>
<summary><strong>Your project</strong> / Build a small evaluation set</summary>
<p></p>

Before changing the code, collect questions and record an acceptable source, a fact the answer must include and whether a handoff is appropriate. Keep paraphrases of the same question together when you split the data. Leave one group untouched.

For a failure, supply the right article manually. If that fixes it, work on retrieval. Otherwise, check whether the article contains the missing fact. Sometimes the next change belongs in the handbook.

</details>

<details>
<summary><strong>Try routing 4,500 real questions</strong></summary>
<p></p>

In the [CLINC150 lab](../../lab/README.en.md#1-intent-routing), the correct topic ranks first 92.47% of the time and appears in the top three 97.42% of the time. Use the first number if the software routes tickets automatically. The second tells you how often a human would find the right option on a three-item shortlist.

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

</details>

<details>
<summary><strong>Code review</strong> / Both versions scored 11 out of 13. What moved?</summary>
<p></p>

The locker category has an identical score in both runs. Join by ID and find the questions that changed. Read the old reply to `u04`. Would you give it credit?

[Open the release review](review.md). Change a question to test the comparison, then shuffle a run and check that row order doesn't matter.

</details>

---

**[Chapter 4. Retrieval and RAG](04_retrieval.md)**

[Back](02_llm.md) / [All chapters](../../README.en.md#curriculum)
