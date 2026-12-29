# ![AI Engineer Roadmap 2027](assets/cover.svg)

<div align="center">

[Русский](README.md) / **English**

[Map](#map) / [Chapters](#curriculum) / [Free books](docs/en/resources.md#free-books) / [FAQ](docs/en/notebooks.md)

</div>

Build a delivery support assistant in Python. Start with a handbook search, then teach the assistant to look up orders and hand a question to a human when the policy doesn't cover it. All nine exercises work without a paid API.

## Where to start

> [!TIP]
> **[Chapter 1. Why did search miss the locker code?](docs/en/01_service.md)**
>
> You can run the first example in your browser with basic Python. To build the full service, follow **Your project** after each exercise.

The assistant's score went up, but it stopped answering [three questions it used to handle](docs/en/review.md). See if you can trace each one. For mid-level interview practice, try the **Code review** exercises at the end of each chapter.

## Map

![AI roadmap. Search, language models, evaluation, order tools, access checks, monitoring, model selection and portfolio work.](assets/map.en.svg)

## Curriculum

Allow about 6-8 hours a week for the full project. Start with the [search code](lab/desk.py) and the [Ollama client](lab/ask.py). Already have a working service? Try [choosing between versions with the same accuracy](docs/en/03_evals.md#what-does-a-mistake-cost).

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

[Free books](docs/en/resources.md#free-books) / [Experiment log](PROGRESS.en.md) / [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/README.en.md)

[![Stars](https://img.shields.io/github/stars/vincere-mori/ai-engineer-roadmap?style=social)](https://github.com/vincere-mori/ai-engineer-roadmap/stargazers) If this helped, leave a star

[CC BY-SA 4.0](LICENSE)
