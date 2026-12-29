# My progress

[Chapters](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.en.md#curriculum) / [Русский](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/PROGRESS.md)

Copy this file into your project. A short explanation or a link to a result is enough for each exercise.

- [ ] [Search and a first API](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/01_service.md#run-a-search). Find a locker code using the word PIN.
- [ ] [Working with a language model](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/02_llm.md#two-questions-about-one-code). Decide when to hand off a question.
- [ ] [Evaluating replies](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/03_evals.md#what-does-a-mistake-cost). Choose between two versions tied on accuracy.
- [ ] [Retrieval and RAG](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/04_retrieval.md#the-missing-paragraph). Find the exception to a return policy.
- [ ] [Tools and agents](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/05_tools.md#three-turns-across-two-conversations). Decide which function to call.
- [ ] [Access and safety](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/06_safety.md#read-the-request-log). Check who can see a cached order.
- [ ] [Deployment and monitoring](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/07_serving.md#read-a-trace). Find four missing seconds.
- [ ] [Choosing a model](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/08_optimization.md#the-cost-of-a-resolution). Compare cost per resolved request.
- [ ] [Portfolio and interviews](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/09_portfolio.md#show-a-tradeoff). Write up a change you can defend.

<details>
<summary><strong>Your project. Track the service build</strong></summary>
<p></p>

- [ ] [Foundations and a first API](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/01_service.md) - Tested search API without a model
- [ ] [Language models](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/02_llm.md) - Validated replies and refusals
- [ ] [Evaluation](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/03_evals.md) - Evaluation set and error report
- [ ] [Retrieval and RAG](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/04_retrieval.md) - Answers linked to evidence
- [ ] [Tools, agents and MCP](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/05_tools.md) - Order lookup and ticket drafts
- [ ] [Access and safety](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/06_safety.md) - Tests for data leaks and duplicate actions
- [ ] [Deployment and monitoring](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/07_serving.md) - Traces, load test and rollback
- [ ] [Model selection and tuning](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/08_optimization.md) - Quality, cost and latency comparison
- [ ] [Portfolio and interviews](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/09_portfolio.md) - Project demo and design review

</details>

## Coding exercises

- [ ] [Will the exception fit](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/04_retrieval.md#will-the-exception-fit)
- [ ] [Latency after retries](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/07_serving.md#latency-after-retries)
- [ ] [Can we start a pilot](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/08_optimization.md#can-we-start-a-pilot)

For each exercise, keep one test that caught a bug in your first attempt.

## Experiment log

Run `python lab/evaluate.py` in the repository root to reproduce the first two rows. Use the next row for a change of your own.

| Version | Change | Correct | Errors | Next decision |
| --- | --- | ---: | --- | --- |
| v0 | One matching word | 7/10 | q07, q08, q09 | Raise the threshold |
| v1 | Two matching words | 9/10 | q06 | Check the locker PIN synonym |
| | | | | |

Keep the question text alongside each changed reply. For a live service, include p95 latency, cost per resolution and when you would roll back.

[Prepare a demo](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/09_portfolio.md#show-a-tradeoff)

## Before release

[Inspect the three new handoffs](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/en/review.md)

| Question | Your decision |
| --- | --- |
| Which data guided the change? What did you hold back? | |
| Who got a worse result? Give one example | |
| How can a teammate reproduce it from a clean checkout? | |
| What would stop the rollout? How would you revert? | |
