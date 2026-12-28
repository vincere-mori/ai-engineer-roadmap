# 1. Foundations and a first API

[Chapter 1 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/01_service.md)

> **Exercise**  |  [Test a search endpoint](#build)

Try the ten search questions first. From the project root, run the last command below if you already have the repository.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python lab/evaluate.py
```

One matching word gives 7/10 correct decisions. Two words give 9/10 but miss the locker PIN. Compare `search(question, min_hits=2)` and `retrieve(question)` in [desk.py](../../lab/desk.py) on the same question.

## Learn

- [ ] Python functions, dictionaries, sets, reading JSONL and unit tests.
- [ ] Git branches, virtual environments and tests in CI.
- [ ] HTTP status codes, data types and request validation.
- [ ] SQL keys, indexes and selecting the latest published article revision.
- [ ] Timeouts, cancellation and bounded concurrency.

## Build

Wrap [search](../../lab/desk.py) in a FastAPI `POST /ask` endpoint. Start with `{"question":"Where is my return label?"}` and a threshold of 2.

| Input | Expected result |
| --- | --- |
| Return label question | 200, `returns` and the article text |
| Cash payment question | 200, `source: null` and an offer to contact support |
| Empty string or missing field | 422 with a validation error |
| Storage unavailable | 503 with a request ID |

Move the articles to SQLite. Keep the original function for comparison. Run the same requests through a test client before and after the move.

**Check.** You can distinguish missing evidence from a storage outage in the logs. Tests never touch the external network.

## Keep responsibilities separate

The FastAPI route validates the request and sets the HTTP status. An `answer` function chooses retrieval or a tool. A repository loads articles, and the model client receives only the question and allowed passages. Swap SQLite for PostgreSQL and rerun the same HTTP tests without an LLM call.

## Reading

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html)

---

> [!TIP]
> **[Go to chapter 2. Language models](02_llm.md)**

[All chapters](../../README.en.md#curriculum)
