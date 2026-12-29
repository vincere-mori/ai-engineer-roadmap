# ![AI Engineer Roadmap 2027](assets/cover.svg)

<div align="center">

[Русский](README.md) / **English** / [Chapters](#curriculum) / [Books](docs/en/resources.md#free-books) / [FAQ](docs/en/notebooks.md)

</div>

Build a Python assistant that checks orders and answers delivery questions from a handbook. You can do all nine exercises without a paid API.

**[Chapter 1. Search for a locker PIN](docs/en/01_service.md)**

## Map

<a href="#curriculum">
  <picture>
    <source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/vincere-mori/ai-engineer-roadmap/main/assets/map-mobile.en.svg">
    <img width="100%" alt="Start at 1-3. Connect the handbook and orders in 4 and 5, then check permissions in 6. Finish with monitoring, cost and a demo in 7-9." src="assets/map.en.svg">
  </picture>
</a>

## Curriculum

| Chapter | Optional |
| --- | --- |
| [01. Python and FastAPI](docs/en/01_service.md) | [First endpoint](docs/en/01_service.md#build) |
| [02. Language models](docs/en/02_llm.md) | [Run Ollama](docs/en/02_llm.md#ollama) |
| [03. Evaluation](docs/en/03_evals.md) | [96-case review](docs/en/review.md) |
| [04. Retrieval and RAG](docs/en/04_retrieval.md) | [pgvector](docs/en/04_retrieval.md#pgvector) |
| [05. Tools and agents](docs/en/05_tools.md) | [MCP](docs/en/05_tools.md#sharing-tools-with-another-client) |
| [06. Access control](docs/en/06_safety.md) | [Access tests](docs/en/06_safety.md#checks-worth-keeping) |
| [07. Monitoring](docs/en/07_serving.md) | [Langfuse](docs/en/07_serving.md#streaming-progress) |
| [08. Model selection](docs/en/08_optimization.md) | [LoRA](docs/en/08_optimization.md#lora) |
| [09. Portfolio](docs/en/09_portfolio.md) | [Mock interview](docs/en/09_portfolio.md#try-a-mock-interview) |

<details>
<summary><strong>How to build the service in 12 weeks</strong></summary>
<p></p>

The [12-week plan](docs/en/resources.md#weekly-guide) assumes 6-8 hours a week. Follow **Your project** after each exercise. Start with the [search code](lab/desk.py) and [Ollama client](lab/ask.py).

Already have a service? Try [comparing two versions tied on accuracy](docs/en/03_evals.md#what-does-a-mistake-cost). For interview practice, open **Code review** at the end of a chapter.

</details>

## First experiment

The handbook says a locker code expires in 48 hours. Can you open the locker twice with the same code?

[Chapter 2](docs/en/02_llm.md#two-questions-about-one-code) shows how the assistant can find the right article and still invent a rule. Compare both versions in the [notebook](lab/ollama.en.ipynb) without installing a model.

<details>
<summary><strong>What else can I try?</strong></summary>
<p></p>

| Experiment | What to check |
| --- | --- |
| [Route 4,500 questions](lab/README.en.md#1-intent-routing) | When should the system pick one of 150 topics? When should it suggest three to an operator? |
| [Run Qwen3 with Ollama](lab/README.en.md#ollama-results) | The assistant got 93 out of 96 right, up from 83. It was tuned on those same questions. [Inspect the mistakes](docs/en/review.md) |
| [Use your own handbook](docs/en/04_retrieval.md) | Pick a policy you know well, like course registration. Can the search find an exception that changes the answer? |

</details>

[Experiment log](PROGRESS.en.md) / [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md)

---

[![Stars](https://img.shields.io/github/stars/vincere-mori/ai-engineer-roadmap?style=social)](https://github.com/vincere-mori/ai-engineer-roadmap/stargazers) If this helped, leave a star

[CC BY-SA 4.0](LICENSE)
