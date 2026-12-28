# ![AI Engineer Roadmap 2027](assets/roadmap.svg)

<div align="center">

[Русский](README.md) / **English**

[Curriculum](#curriculum) / [Lab](lab/README.en.md) / [Free resources](docs/en/resources.md) / [Progress](PROGRESS.en.md) / [Interview](docs/en/09_portfolio.md)

</div>

**How do you build a support assistant customers can rely on?** In 12 weeks, turn a four-article search function into a service with conversation memory, order lookups and answer evaluation.

## Where to start

- **No keys or installs.** Check when [search should abstain](#first-experiment).
- **Real data.** Reproduce [routing on 4,500 queries](lab/README.en.md). The correct intent ranked first **92.47%** of the time and appeared in the top three **97.42%** of the time.
- **Local LLM.** The [Ollama assistant](lab/README.en.md#ollama-results) improved from 20/24 to **24/24** on the original questions. On all 96 cases it reached **96.9%** after tuning. See the first-pass results alongside the fixes.

[Explore the runs in marimo](docs/en/notebooks.md) / [Open in Colab, RU](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb) / [Free books](docs/en/resources.md#free-books)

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

**Try it.** Add a synonym for `PIN`, rerun the experiment and check that the locker rental question still gets no answer. Write five new questions before your next change. These [ten cases](lab/cases.jsonl) help debug retrieval. They say little about the quality of a deployed assistant.

## Choose your focus

- For RAG, use a public handbook and test what happens when a policy expires.
- For backend engineering, focus on permissions, timeouts and duplicate ticket submissions.
- For model work, compare a short prompt, examples in context and fine-tuning on the same task.

Keep an [experiment log](PROGRESS.en.md). For training models from scratch, math and MLOps, see the [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md).
