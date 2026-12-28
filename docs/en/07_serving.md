# 7. Deployment and monitoring

[Chapter 7 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/07_serving.md)

> **Exercise**  |  [Find a slow request](#build)

Customers see total waiting time. Split a request into retrieval, generation and tool calls to find the source of a delay.

## What to measure

| Signal | Interpretation |
| --- | --- |
| Time to first token (TTFT) | How long the customer waits for output to begin |
| End-to-end p50 and p95 | Typical and slow requests |
| Task success rate | Whether the customer finished without contacting support again |
| Cost per resolution | Cost of all attempts / resolved tasks over the same period |

If no tasks succeed, report total spend and zero successes separately.

## Build

- [ ] Package the service in Docker. Separate process health from readiness to accept traffic.
- [ ] Connect spans with a trace ID. Record model, prompt and index versions, tokens, retries and failures. Avoid logging raw messages by default.
- [ ] Replay the same workload at concurrency 1 and 10. Report sample size, warm-up and test environment limits.
- [ ] Slow down a test dependency. Check the overall deadline, queue bound and human handoff.
- [ ] Run tests and compare against the previous release in CI. Roll back the model, prompt and index as a compatible set.

**Check.** Introduce a failure in staging. Locate the slow step in one trace and show recovery after rollback.

## Streaming and Langfuse

Separate job creation from reading updates. `POST /ask` creates a request and returns its ID. Subscribe via `GET /requests/{id}/events`. Check ownership on both connection and reconnection.

| SSE event | What the client receives |
| --- | --- |
| `status` | Current stage, such as "Searching the handbook" |
| `delta` | Text fragment safe to show |
| `done` | Validated result with sources |
| `error` | Error code and support reference |

When full validation is required, send progress only until the entire answer passes. Disconnect before `done`. Verify replay by event ID without creating a second ticket.

In Langfuse, group retrieval, tool calls and generation under one trace. Add anonymized failures to an evaluation dataset. Compare two prompt versions on it, then check improvements on fresh queries.

[FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/) / [Tracing](https://langfuse.com/docs/observability/overview) / [Evaluation](https://langfuse.com/docs/evaluation/overview)

## Reading

- [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Docker Learn](https://docs.docker.com/learn/)

---

> [!TIP]
> **[Go to chapter 8. Model selection and tuning](08_optimization.md)**

[Back](06_safety.md) / [All chapters](../../README.en.md#curriculum)
