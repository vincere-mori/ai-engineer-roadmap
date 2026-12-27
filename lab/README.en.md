# AI engineering lab

[Curriculum](../README.en.md) / [Русский](README.md)

Three independent exercises. Run commands from the repository root.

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

**Scope.** These scores cover known intents. They do not measure LLM answer quality or rejection of unfamiliar topics.

**Next experiment.** Use `val` and `oos_val` to select a handoff threshold. LinearSVC decision scores are not probabilities. Evaluate on `test` and `oos_test`, reporting false rejections and missed unknowns separately.

## 2. Search and abstention

```bash
python lab/evaluate.py
python -m unittest discover -s lab
```

[Search](desk.py) counts distinct common words. Compare thresholds 1 and 2 on [ten questions](cases.jsonl). At threshold 2 the code article is lost on `q06`. Add a `PIN` synonym, then a new query about a banking PIN to test where the fix breaks.

## 3. Generate a grounded answer

Use [Ollama](https://docs.ollama.com/quickstart) with its local server running. The first command downloads [model weights](https://ollama.com/library/qwen3:1.7b). The tests run without them.

```bash
ollama pull qwen3:1.7b
python lab/ask.py "How long is my locker code valid?"
python lab/ask.py "How much is express delivery?"
```

The [client](ask.py) sends only the question and retrieved article to `127.0.0.1`. The model chooses an answer or handoff. The client attaches the source ID and validates JSON fields.

- Check the 48-hour fact and `locker` source in the first case.
- The second should return `handoff` without contacting the model.
- Try `Does the locker code cost money?`. The article matches but contains no price. This tests the model's own judgment.

## Ollama results

**20 of 24 decisions correct (83.3%)** in each of two local runs. Status, answer text and source matched for every question across runs. Both runs used the same questions.

[First run](qwen3-1.7b.json) / [Repeat and control](qwen3-1.7b-repeat.json) / [Evaluation code](evaluate_ollama.py)

We used [10 original questions](cases.jsonl) and [14 additional ones](ollama_cases.jsonl), all in English. Twelve have an answer and twelve require a handoff. Eight of the latter deliberately match an article that lacks the requested fact.

| Check | Correct |
| --- | ---: |
| End-to-end assistant | 20/24 |
| Qwen3 decisions alone | 16/19 |
| Answerable questions with the right source | 9/12 |
| Handoffs on unanswerable questions | 11/12 |
| Of those, matches with a missing fact | 7/8 |

Retrieval stopped five queries before calling the model. Four of those handoffs were correct. The script checks status and source. A manual reading confirmed that the articles supported nine of the ten substantive replies. The application supplies the text `Please contact support.`

### Error analysis

| Case | What happened |
| --- | --- |
| `q02` | The model declined an address change question. The article allows changes before dispatch. It answered the more specific `q14` correctly. |
| `q05` | It declined a question about a photo. The label assumes a damage report, which the question leaves implicit. |
| `q06` | Retrieval missed the article because of the word `PIN`. Given the reference article directly, Qwen3 replied "Your PIN expires in 48 hours." This control was excluded from the scores. |
| `q18` | The model said the code was single-use. The article specifies only its lifetime. |

### Setup and latency

28 December 2026. Ollama 0.17.7, `qwen3:1.7b`, Q4_K_M, AMD Ryzen 5 1600 CPU, 4096-token context. We kept the existing [client](ask.py) settings. Retrieval requires two matches, `temperature=0`, `think=false`, `num_predict=160`.

| Run | Median | p95 |
| --- | ---: | ---: |
| 1 | 3.06 s | 5.31 s |
| 2 | 2.50 s | 4.30 s |

Timing covers `ask()` for 19 sequential model-backed requests after one warm-up call. With 19 observations, nearest-rank p95 equals the maximum. This set covers four fictional articles.

### Reproduce

Run the first command with Ollama running and the model installed. The second recomputes metrics from recorded responses offline.

```bash
python lab/evaluate_ollama.py --output my-run.json
python lab/evaluate_ollama.py --replay lab/qwen3-1.7b-repeat.json
```

[Client tests](test_ask.py) use simulated HTTP. [Report checks](test_ollama_report.py) use saved responses. See [chapter 3](../docs/en/03_evals.md) for the evaluation method.
