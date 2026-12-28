# ![AI Engineer Roadmap 2027](assets/roadmap.svg)

<div align="center">

[Русский](README.md) / **English**

[Curriculum](#curriculum) / [Lab](lab/README.en.md) / [Free resources](docs/en/resources.md) / [Progress](PROGRESS.en.md) / [Interview](docs/en/09_portfolio.md)

</div>

This guide is for Python developers building their first application with a language model. The lab includes a four-article delivery handbook, a search function, an Ollama client and saved replies. You build the API and add order lookups as you work through the chapters.

## Where to start

> [!TIP]
> **[Start with chapter 1. Search and a first API](docs/en/01_service.md)**
>
> The first exercise uses ten questions and the Python standard library. [Notebook FAQ](docs/en/notebooks.md)

Already working with a model? Open [the evaluation chapter](docs/en/03_evals.md) or [view the saved notebook](lab/ollama.ipynb). Two versions scored 21/24 on the same set, with very different mistakes. The [full report](lab/README.en.md#ollama-results) includes first-pass results and the 93/96 score after tuning.

## Curriculum

Allow 6-8 hours a week if you know basic Python. Start with the standard library. Already building APIs? Skip to chapter two.

| Week | Topic | Deliverable |
| :---: | --- | --- |
| 1 | [Foundations and a first API](docs/en/01_service.md) | Tested search API without a model |
| 2-3 | [Language models](docs/en/02_llm.md) | Validated replies and refusals |
| 4 | [Evaluation](docs/en/03_evals.md) | Evaluation set and error report |
| 5-6 | [RAG and pgvector](docs/en/04_retrieval.md) | Answers linked to evidence |
| 7 | [LangGraph and MCP](docs/en/05_tools.md) | Conversation state and ticket drafts |
| 8 | [Access and safety](docs/en/06_safety.md) | Tests for data leaks and duplicate actions |
| 9-10 | [Deployment and monitoring](docs/en/07_serving.md) | Streaming and Langfuse traces |
| 11 | [Model selection and tuning](docs/en/08_optimization.md) | Quality, cost and latency comparison |
| 12 | [Portfolio and interviews](docs/en/09_portfolio.md) | Project demo and design review |

## First experiment

All you need is Python 3.10+. The [search code](lab/desk.py) picks the best of four fictional articles by counting matching words. It abstains on ties or when the best score falls below the threshold. The table counts correct matches and correct skips.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python lab/evaluate.py
python -m unittest discover -s lab
```

| Words | Article | Skip | Total |
| --- | ---: | ---: | ---: |
| 1 | 6/6 | 1/4 | 7/10 |
| 2 | 5/6 | 4/4 | 9/10 |

The stricter rule removed three false matches but missed `q06`. The customer called the code a `PIN`. Only `locker` matched the article.

Compare `search(question, min_hits=2)` and `retrieve(question)` in [desk.py](lab/desk.py). The latter already handles the locker PIN. Check that a card PIN and a locker rental question still produce no result.

**[Continue with the API exercise in chapter 1](docs/en/01_service.md#build)**

## Choose your focus

- For RAG, use a public handbook and test what happens when a policy expires.
- For backend engineering, focus on permissions, timeouts and duplicate ticket submissions.
- For model work, compare a short prompt, examples in context and fine-tuning on the same task.

Keep an [experiment log](PROGRESS.en.md). For training models from scratch, math and MLOps, see the [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md).
