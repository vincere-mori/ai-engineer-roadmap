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
