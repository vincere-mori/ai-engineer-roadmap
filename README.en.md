<div align="center">

# AI Engineer Roadmap 2027

[Русский](README.md) / **English**

[Curriculum](#curriculum) / [First experiment](#first-experiment) / [Progress](PROGRESS.en.md) / [Interview](docs/en/09_portfolio.md)

</div>

A customer asks how much express delivery costs. The help center has an article about **changing a delivery address**. How can the assistant tell that the article doesn't answer the question? When should it hand off to a human?

Build a delivery support assistant in 12 weeks. Start with keyword search, then add answers backed by policy documents, order lookups and support ticket drafts. Each chapter gives you a task and a way to check the result.

## Curriculum

Allow 6-8 hours per week if you know basic Python. Already building APIs? Run the [experiment](#first-experiment) and skip to language models. Allow extra time if you're new to Python.

| Week | Topic | Deliverable |
| :---: | --- | --- |
| 1 | [Foundations and a first API](docs/en/01_service.md) | Tested search API without a model |
| 2-3 | [Language models](docs/en/02_llm.md) | Validated replies and refusals |
| 4 | [Evaluation](docs/en/03_evals.md) | Evaluation set and error report |
| 5-6 | [Retrieval and RAG](docs/en/04_retrieval.md) | Answers linked to evidence |
| 7 | [Tools, agents and MCP](docs/en/05_tools.md) | Order lookup and ticket drafts |
| 8 | [Access and safety](docs/en/06_safety.md) | Tests for data leaks and duplicate actions |
| 9-10 | [Deployment and monitoring](docs/en/07_serving.md) | Traces, load test and rollback |
| 11 | [Model selection and tuning](docs/en/08_optimization.md) | Quality, cost and latency comparison |
| 12 | [Portfolio and interviews](docs/en/09_portfolio.md) | Project demo and design review |

## First experiment

All you need is Python 3.10+. The [search code](lab/desk.py) picks the best of four fictional articles by counting matching words. It abstains on ties or when the best score falls below the threshold.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python lab/evaluate.py
python -m unittest discover -s lab
```

| Threshold | Correct article | Correct abstention | Overall |
| --- | ---: | ---: | ---: |
| 1 word | 6/6 | 1/4 | 7/10 |
| 2 words | 5/6 | 4/4 | 9/10 |

The stricter rule removed three false matches but missed `q06`. The customer called the code a `PIN`. Only `locker` matched the article.

**Try it.** Add a synonym for `PIN`, rerun the experiment and check that the locker rental question still gets no answer. Write five new questions before your next change. These [ten cases](lab/cases.jsonl) help debug retrieval. They say little about the quality of a deployed assistant.

## Choose your focus

- For RAG, use a public handbook and test what happens when a policy expires.
- For backend engineering, focus on permissions, timeouts and duplicate ticket submissions.
- For model work, compare a short prompt, examples in context and fine-tuning on the same task.

Keep an [experiment log](PROGRESS.en.md). For training models from scratch, math and MLOps, see the [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md).
