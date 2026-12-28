# 3. Evaluation

[Chapter 3 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/03_evals.md)

> **Exercise**  |  [Compare the saved runs](#local-run-review)

The system can fetch the wrong article or misstate the right one. Evaluate the two steps separately to find out which one to fix.

## Build a dataset

- [ ] Start from the [retrieval cases](../../lab/cases.jsonl). Each `expected` value is an article ID or `null`.
- [ ] Add typos, paraphrases, unanswerable questions and conflicting document revisions.
- [ ] For generation, record required facts and forbidden claims separately. For `q06`, require 48 hours and reject any promise of an extension.
- [ ] Group variants of each question together. Hold out entire groups for the final check.

## Compute metrics

| Metric | Numerator | Denominator |
| --- | --- | --- |
| Hit@k | Correct article among the top k | Answerable questions |
| Correct abstention | Assistant abstained | Unanswerable questions |
| Answer precision | All facts correct and supported | Answers given |
| Coverage | Answers given | All questions |

Run twice. Supply the reference article first, then enable retrieval. Compare outcomes by question ID. Repeat unstable generations and report the spread.

**Check.** Include one retrieval error and one generation error in the report. If a model grades the answers, compare its calls with human labels on ambiguous cases first.

## Local run review

[Read the notebook with outputs](../../lab/ollama.ipynb). Both runs in the default comparison scored 21/24. Compare the cost of unnecessary handoffs and unsupported answers.

Compare `q06` and `q18` in the [Ollama run](../../lab/README.en.md#ollama-results). Supplying the reference article fixed the first case. In the second, the model already had the right article but invented a restriction. Open the [comparison notebook](../../lab/ollama.ipynb). Compare the first and final runs on the last set. Why should a new evaluation use different questions?

## Practice with 150 intents

Run the [intent classifier](../../lab/README.en.md). Isolate errors between two similar topics. Compare automatic routing with a three-item shortlist. Include out-of-scope examples for rejection tests.

## Reading

- [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

---

> [!TIP]
> **[Go to chapter 4. Retrieval and RAG](04_retrieval.md)**

[Back](02_llm.md) / [All chapters](../../README.en.md#curriculum)
