# 7. Deployment and monitoring

[Curriculum](../../README.en.md) / [Русский](../ru/07_serving.md)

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

## Reading

- [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Docker Learn](https://docs.docker.com/learn/)

---

[6. Access and safety](06_safety.md) / [Curriculum](../../README.en.md) / [8. Model selection and tuning](08_optimization.md)
