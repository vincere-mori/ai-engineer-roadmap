# ![AI Engineer Roadmap 2027](assets/roadmap.svg)

<div align="center">

[Русский](README.md) / **English**

[Chapters](#curriculum) / [Free books](docs/en/resources.md#free-books) / [FAQ](docs/en/notebooks.md)

</div>

A guide to building applications with language models for people who know a little Python. The example is a delivery company's support assistant. Its entire handbook fits on one screen, so you can check every answer yourself.

## Where to start

> [!TIP]
> **[Start with chapter 1. Search and a first API](docs/en/01_service.md)**
>
> Run a few lines of Python in your browser to find out why a search for *locker PIN* misses an article about a *locker code*.

Each chapter has a short exercise with an answer you can check. You can do all nine without a server or a paid API. Already working on an assistant? Try [choosing between two versions with the same accuracy](docs/en/03_evals.md#what-does-a-mistake-cost).

## Curriculum

To build the service as you go, open **Your project** after each exercise. The repository includes the [search code](lab/desk.py), an [Ollama client](lab/ask.py) and saved runs. You'll write the API and add order lookups. The schedule allows about 6-8 hours a week for that route.

| Week | Chapter | Exercise |
| :---: | --- | --- |
| 1 | [01. Search and FastAPI](docs/en/01_service.md) | Find a locker code using the word PIN |
| 2-3 | [02. Language models](docs/en/02_llm.md) | Decide when to hand off a question |
| 4 | [03. Evaluation](docs/en/03_evals.md) | Choose between two versions tied on accuracy |
| 5-6 | [04. Retrieval and RAG](docs/en/04_retrieval.md) | Find the exception to a return policy |
| 7 | [05. Tools and agents](docs/en/05_tools.md) | Decide which function to call |
| 8 | [06. Access and safety](docs/en/06_safety.md) | Check who can see a cached order |
| 9-10 | [07. Monitoring](docs/en/07_serving.md) | Find four missing seconds |
| 11 | [08. Model selection](docs/en/08_optimization.md) | Compare cost per resolved request |
| 12 | [09. Portfolio](docs/en/09_portfolio.md) | Write up a change you can defend |

## First experiment

The handbook says a locker code expires in 48 hours. Can a customer use it twice? Both questions retrieve the same article. Only one has an answer in it.

[Chapter 2](docs/en/02_llm.md#two-questions-about-one-code) walks through the decision. The [notebook](lab/ollama.en.ipynb) lets you compare actual replies without installing a model.

<details>
<summary><strong>More experiments you can run</strong></summary>

- [Route 4,500 questions across 150 topics](lab/README.en.md#1-intent-routing). Compare automatic routing with showing an operator three possible topics.
- [Repeat the local Qwen3 experiment](lab/README.en.md#ollama-results). The system went from 83 to 93 correct decisions on 96 questions after tuning on those examples. The report includes the earlier runs.
- [Try your own handbook](docs/en/04_retrieval.md). Pick one you know well enough to spot a missing exception, such as a course registration policy.

</details>

[Experiment log](PROGRESS.en.md) / [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md)

[![GitHub stars](https://img.shields.io/github/stars/vincere-mori/ai-engineer-roadmap?style=social)](https://github.com/vincere-mori/ai-engineer-roadmap/stargazers) If this roadmap helped you, give it a star on GitHub.

[CC BY-SA 4.0](LICENSE)
