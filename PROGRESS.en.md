# My progress

[Curriculum](README.en.md) / [Русский](PROGRESS.md)

Copy this template into your project. Link each item to your work.

- [ ] [Foundations and a first API](docs/en/01_service.md) - Tested search API without a model
- [ ] [Language models](docs/en/02_llm.md) - Validated replies and refusals
- [ ] [Evaluation](docs/en/03_evals.md) - Evaluation set and error report
- [ ] [Retrieval and RAG](docs/en/04_retrieval.md) - Answers linked to evidence
- [ ] [Tools, agents and MCP](docs/en/05_tools.md) - Order lookup and ticket drafts
- [ ] [Access and safety](docs/en/06_safety.md) - Tests for data leaks and duplicate actions
- [ ] [Deployment and monitoring](docs/en/07_serving.md) - Traces, load test and rollback
- [ ] [Model selection and tuning](docs/en/08_optimization.md) - Quality, cost and latency comparison
- [ ] [Portfolio and interviews](docs/en/09_portfolio.md) - Project demo and design review

## Experiment log

| Version | Change | Dataset | Metric | Failure | Decision |
| --- | --- | --- | --- | --- | --- |
| v0 | min_hits=1 | lab | 7/10 | q07, q08, q09 | Raise threshold |
| v1 | min_hits=2 | lab | 9/10 | q06 | Test synonyms |

For the live service, include p95 latency, cost per resolved request and a rollback condition.
