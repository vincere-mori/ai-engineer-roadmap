# 9. Portfolio and interviews

[Chapter 9 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/09_portfolio.md)

> **Exercise**  |  [Rehearse the demo](#mock-interview)

Give a short demo to someone seeing the service for the first time. Start with a delivery question. Show the article, answer and trace span where the application chose a tool or a handoff.

## What to include

- [ ] README with the problem, sample requests and a local command using test data.
- [ ] Service diagram showing access boundaries and external dependencies.
- [ ] Test cases, index version and comparison with keyword search.
- [ ] Task success, p95 and cost table. Label measurements that used stubs.
- [ ] One reproducible failure, the fix and a regression test.

## Before the demo

Choose one case per branch and record the expected result before running.

| Situation | Evidence |
| --- | --- |
| Code valid for 48 hours | Current article and exact duration |
| Missing price | Handoff without an invented number |
| "When will it arrive?" | Known order in this thread, clarification in a new one |
| Two submissions | One ticket in storage |
| Interrupted stream | Subscription resumes without repeating the action |

## Mock interview

Answer each question before opening the notes.

<details>
<summary>Hit@3 improved but more customers ask for a human. What do you check?</summary>

Compare identical queries. Inspect which passages survived context truncation and check for conflicting versions. Supply the correct passage manually. Break down answers and refusals by query type.

</details>

<details>
<summary>How do you avoid duplicate tickets after a timeout?</summary>

Retry with the same operation key. The server checks ownership and arguments, then returns the stored result or processing status. An external ticket service needs its own deduplication mechanism or a status check before retrying.

</details>

<details>
<summary>Token prices halved but support costs increased. Why?</summary>

Check context length, steps per task, retries and resolution rate. Compute the total cost of all attempts per successful resolution.

</details>

**Final check.** Another developer can run your demo, reproduce the table and find a case where the simpler approach wins.

---

> [!TIP]
> **[Record your project results](../../PROGRESS.en.md)**

[Back](08_optimization.md) / [All chapters](../../README.en.md#curriculum)
