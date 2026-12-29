# AI engineering lab

[Curriculum](../README.en.md) / [Русский](README.md) / [Who got a worse answer?](../docs/en/review.md)

Start with [search in chapter 1](../docs/en/01_service.md#run-a-search). You can [inspect the Qwen3 replies](#ollama-results) without installing a model.

**[Open in Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb)** / [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm) / [Save a copy](../docs/en/notebooks.md#saving-your-work)

## Coding exercises

1. [Will the exception fit](../docs/en/04_retrieval.md#will-the-exception-fit) in chapter 4
2. [Latency after retries](../docs/en/07_serving.md#latency-after-retries) in chapter 7
3. [Can we start a pilot](../docs/en/08_optimization.md#can-we-start-a-pilot) in chapter 8

These are exercises 4-6 in [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb#scrollTo=pack_context-task) and molab. Complete exercise 5 before `release`.

To work locally, edit [practice.py](practice.py). [Run the tests](../docs/en/notebooks.md#coding-exercises)

<details>
<summary><strong>Get the project</strong></summary>
<p></p>

These three exercises use only the Python 3.11+ standard library.

Clone once, then run the commands from the `ai-engineer-roadmap` directory.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
```

</details>

## 1. Intent routing

Does the customer want to check a credit score or improve it? Choose one of 150 intents in [CLINC150](https://github.com/clinc/oos-eval).

```bash
python -m pip install scikit-learn
python lab/intents.py
```

The [script](intents.py) fetches JSON at a pinned revision. Removing two exact test overlaps after case and whitespace normalization leaves 14,998 training utterances. Only training data contributes to the vocabulary and TF-IDF weights. The original test set has 4,500 English queries, 30 per intent.

| LinearSVC features | Correct first choices | Top-1 | Top-3 | Macro F1 |
| --- | ---: | ---: | ---: | ---: |
| Words | 4,109 | 91.31% | 96.56% | 0.9121 |
| Words, word pairs and 3-5 character sequences | 4,161 | **92.47%** | **97.42%** | **0.9235** |

On Python 3.12 with scikit-learn 1.9.0, the second model routed 52 additional queries correctly. It still confused `improve_credit_score` with `credit_score` eight times. Use Top-1 for automatic routing and Top-3 when a human picks one of three suggestions.

Every test question here belongs to a known topic. To find out how the classifier handles unfamiliar ones, add a separate test.

Use `val` and `oos_val` to select a handoff threshold. LinearSVC decision scores are not probabilities. Evaluate on `test` and `oos_test`, reporting false rejections and missed unknowns separately.

[Back to evaluation](../docs/en/03_evals.md#what-does-a-mistake-cost)

## 2. Search and abstention

```bash
python lab/evaluate.py
python -m unittest discover -s lab
```

[Search](desk.py) counts distinct common words. Compare thresholds 1 and 2 on [ten questions](cases.jsonl). The higher threshold misses the locker article on `q06`. Try the same request with `retrieve()`, then change the question to one about a bank PIN. [Why does context matter?](../docs/en/01_service.md#a-threshold-that-loses-a-good-match)

## 3. Answer from a retrieved article

Use [Ollama](https://docs.ollama.com/quickstart) with its local server running. The first command downloads [model weights](https://ollama.com/library/qwen3:1.7b). The tests run without them.

```bash
ollama pull qwen3:1.7b
python lab/ask.py "How long is my locker code valid?"
python lab/ask.py "How much is express delivery?"
```

The [client](ask.py) sends the question, retrieved article and its scope to local Ollama. Qwen3 judges whether that article answers the question. The client checks for unsupported details and quotes the one-sentence article verbatim when appropriate.

Try asking how long the code is valid, then how many times it can be used. Both retrieve the same article. Only the first question has an answer.

## Ollama results

The revised assistant got all four previously missed questions right on the original set. Across all 96 questions, the score rose from **83/96 (86.5%) to 93/96 (96.9%)**. These figures measure the full system after tuning on these questions, including the last set.

In the notebook, **First pass** shows the last set before fixes. Use **After review** for the final row in the table below.

[Preview the notebook on GitHub](ollama.en.ipynb) / [Evaluation code](evaluate_ollama.py)

The first three exercises use saved Qwen3 replies. Price a decision, find the questions that got worse and group errors by article. Each exercise has its own check, hint and solution.

| Set | Before | After | Remaining errors |
| --- | ---: | ---: | --- |
| [Original 10](cases.jsonl) and [14 more](ollama_cases.jsonl) | [20/24](qwen3-1.7b.json) | [24/24](runs/original-after.json) | None |
| [Paraphrases](extra_cases.jsonl) | [22/24](runs/extra-before.json) | [24/24](runs/extra-after.json) | None |
| [Hard cases](check_cases.jsonl) | [20/24](runs/check-before.json) | [22/24](runs/check-after.json) | Two unnecessary handoffs |
| [Last set](unseen_cases.jsonl) | [21/24](runs/unseen-before.json) | [23/24](runs/unseen-after.json) | One unnecessary handoff |

A correct decision requires either `answered` with the expected source or `handoff` with no source when the fact is missing. The comparison checks IDs, questions and labels. Scoring free-form prose is outside this metric.

| Measure | Before | After |
| --- | ---: | ---: |
| Answerable with the right source | 38/48 | 45/48 |
| Correct handoff on missing facts | 45/48 | 48/48 |
| Qwen3 decisions among model calls | 69/80 | 73/84 |
| Assistant on the original set | 83.3% | 100% |

Retrieval stopped 12 of 96 requests in the new version. Qwen3 got 73 of the other 84 right. A [small vocabulary check](ask.py) blocked eight further unsupported answers, for example a question about image format when the article only asks for a photo. This heuristic can miss synonyms or block legitimate answers. Compare `retrieved`, `model_status`, `missing` and `status` in the JSON.

### Four original errors

| ID | Before | After |
| --- | --- | --- |
| `q02` | Declined a general address change question | The scope permits a conditional answer. Change the address before dispatch. |
| `q05` | Declined a photo question | The full quote makes the damage-report context explicit. The question itself is ambiguous. |
| `q06` | Retrieval missed PIN | Treat PIN as a code only in a locker context. The model sees the original question. |
| `q18` | Invented a single-use restriction | The model hands off. A lifetime says nothing about usage count. |

### Generalization

After the first perfect original run, [paraphrases scored 21/24](runs/extra-first.json). A later candidate scored [17/24 on hard cases](runs/check-first.json). This is why the table shows all four sets.

On the [first pass over the last set](runs/unseen-first.json), the candidate scored **21/24 (87.5%)**, tied with the original client. Adding checks for address restrictions and printing options after seeing these errors raised that score to 23/24. A fresh independent set is needed to estimate generalization.

Three unnecessary handoffs remain. Two questions suggest durations of 60 and 24 hours (`c02`, `u04`). The third asks about printing a return label oneself (`c08`). All three retrieved the right article.

### Setup and latency

Ollama 0.17.7, `qwen3:1.7b`, Q4_K_M, AMD Ryzen 5 1600 CPU, 4096-token context. Same model digest, four fictional articles and settings across runs. Temperature 0, `think=false`, `num_predict=160`.

| Original set | Correct | Median | p95 |
| --- | ---: | ---: | ---: |
| [Before](qwen3-1.7b.json) | 20/24 | 3.06 s | 5.31 s |
| [Before, repeat](qwen3-1.7b-repeat.json) | 20/24 | 2.50 s | 4.30 s |
| [After](runs/original-after.json) | 24/24 | 1.97 s | 2.69 s |
| [After, repeat](runs/original-after-repeat.json) | 24/24 | 1.89 s | 2.88 s |

Timings cover `ask()` after one warm-up, for model-backed calls only (19 before, 20 after). We used nearest-rank p95. The model now generates just a status, which changes the workload. Repeats count as the same questions.

[Compute p95 from the saved questions](../docs/en/07_serving.md#read-a-trace)

### Reproduce

Compare recorded runs offline.

```bash
python lab/evaluate_ollama.py --compare lab/qwen3-1.7b.json lab/runs/original-after.json
python lab/evaluate_ollama.py --compare lab/runs/unseen-first.json lab/runs/unseen-after.json
```

For new runs, start Ollama and install the model first.

```bash
python lab/evaluate_ollama.py --output my-original.json
python lab/evaluate_ollama.py --suite extra --output my-extra.json
python lab/evaluate_ollama.py --suite check --output my-check.json
python lab/evaluate_ollama.py --suite unseen --output my-last.json
python lab/evaluate_ollama.py --compare lab/qwen3-1.7b.json my-original.json
```

The [old evaluation script](https://github.com/vincere-mori/ai-engineer-roadmap/tree/d5f405fa94fb28d31835ba1492ad2451a534e0e3/lab) reads two files. To repeat the additional baseline runs, use a separate checkout of that revision, put the selected set in `lab/cases.jsonl` and leave `lab/ollama_cases.jsonl` empty.

[Client tests](test_ask.py) mock HTTP. [Report checks](test_ollama_report.py) use saved responses. See [chapter 3](../docs/en/03_evals.md) for the evaluation method.

**[Compare the cost of mistakes in chapter 3](../docs/en/03_evals.md#what-does-a-mistake-cost)**
