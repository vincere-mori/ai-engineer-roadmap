# 7. Deployment and monitoring

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/07_serving.md)

> **Exercise** / [Find four missing seconds](#read-a-trace)

A customer used to wait one second for a reply. Now it takes five. Before changing models, trace one slow request. Give the queue, search, order lookup and generation steps the same request ID so you can see where the time went.

## Read a trace

These example timings are in milliseconds. Each step starts when the previous one finishes.

| Stage | Earlier | Now |
| --- | ---: | ---: |
| Queue | 50 | 50 |
| Search | 100 | 100 |
| Order lookup | 150 | 4,150 |
| Generation | 700 | 700 |

Where did the extra four seconds go? If you cut generation time in half, how long would the customer still wait?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Subtract the earlier time from the new time for each stage. For the second question, change just one row and add up the stages again.

</details>

<details>
<summary><strong>Check the arithmetic</strong></summary>
<p></p>

Order lookup took 4,000 ms longer. Halving generation time would still leave `50 + 100 + 4150 + 350 = 4650` ms of waiting. I'd look inside `get_order` first. How long did it wait for a database connection?

</details>

<details>
<summary><strong>Measure p95 on saved Qwen3 replies</strong></summary>
<p></p>

A few requests in the [original Qwen3 run](../../lab/qwen3-1.7b.json) took less than a millisecond. How? Compute p95 once for all questions and once for requests that reached the model. Which figure would you use to discuss customer wait time?

Create `latency.py` next to the `lab` folder in the [chapter 1 project](01_service.md#run-a-search). For a nonempty list return `(request count, question ID at p95, time in ms)`. Use the nearest-rank convention. For 100 requests take the 95th fastest. Round a fractional rank up.

```python
import json
from math import ceil
from pathlib import Path

def slow_case(rows):
    return None

rows = json.loads(Path("lab/qwen3-1.7b.json").read_text(encoding="utf-8"))["results"]
calls = [row for row in rows if row["retrieved"] is not None]
print(slow_case(rows))
print(slow_case(calls))
```

Run `python latency.py`. No Ollama setup required. As a quick test, pass 20 rows with times from 1 to 20 ms. You should get 19 ms.

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Sort whole rows to keep their IDs. Ranks start at one, Python indices at zero.

</details>

<details>
<summary><strong>Check the code and find the slow question</strong></summary>
<p></p>

```python
def slow_case(rows):
    ordered = sorted(rows, key=lambda row: row["ms"])
    rank = ceil(0.95 * len(ordered))
    row = ordered[rank - 1]
    return len(ordered), row["id"], row["ms"]
```

| Requests | Rank | Question | p95 in ms |
| --- | ---: | --- | ---: |
| All 24 | 23 | q04 | 3977.42 |
| 19 with a model call | 19 | q18 | 5313.37 |

Search found no matching article for five questions, so the assistant handed them off immediately. With only 19 model calls, p95 is the maximum. A single slow locker reply sets the result.

The [script](../../lab/evaluate_ollama.py) timed `ask()` after warm-up. The first row is closer to customer wait time, but omits the service queue and client network. The second includes search and reply handling. Time generation separately to compare models.

To verify the second row, run `python lab/evaluate_ollama.py --replay lab/qwen3-1.7b.json` and look for `Warm calls`.

</details>

</details>

<details>
<summary><strong>Your project</strong> / Measure the search API</summary>
<p></p>

Run [the FastAPI example](01_service.md#build) locally. Measure time around `retrieve` with `time.perf_counter()`. Send the same questions one by one, then concurrently. Repeat inside Docker if you have a container.

Set deadlines and a limit on concurrent model calls. Test retries on reads before you try writes with [idempotency keys](06_safety.md#read-the-request-log).

Record median and p95 end-to-end latency. For streaming generation, measure time to first token separately from the first status message. Split requests that reach the model from quick handoffs. More handoffs can improve the median while generation gets slower.

In a test environment, delay an order lookup. Locate the step in a trace and roll back. Record the code revision, prompt, model and index together.

</details>

## Streaming progress

For a slow task, `POST /ask` can return a request ID. The browser subscribes to `GET /requests/{id}/events` using server-sent events (SSE). Check ownership at connection time and again on reconnect.

| Event | Payload |
| --- | --- |
| `status` | Current step, such as “Looking up your order” |
| `delta` | A fragment that's safe to display |
| `done` | Validated reply with sources |
| `error` | Error code and a reference for support |

If you need the complete answer to validate it, stream only progress until validation finishes. Disconnect before `done`. Resume using the last event ID without creating another ticket.

In Langfuse, group retrieval, tool calls and generation under one trace. Save anonymized failures for prompt comparisons. Check the next version on fresh questions too.

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/)
- [Tracing](https://langfuse.com/docs/observability/overview)
- [Evaluation](https://langfuse.com/docs/evaluation/overview)
- [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Docker Learn](https://docs.docker.com/learn/)

</details>

<details>
<summary><strong>Code review</strong> / Why doesn't p95 add up?</summary>
<p></p>

Make 100 traces. Search takes 900 ms in the first ten. Generation takes 900 ms in the next ten. Each stage takes 100 ms otherwise. Run the stages sequentially.

Sort the values and use the 95th observation, counting from one. Each stage has a p95 of 900 ms, yet the whole request has a p95 of 1,000 ms. The slow stages hit different requests. Move both slowdowns to the first ten traces and check that p95 becomes 1,800 ms.

</details>

---

**[Chapter 8. Choosing a model](08_optimization.md)**

[Back](06_safety.md) / [All chapters](../../README.en.md#curriculum)
