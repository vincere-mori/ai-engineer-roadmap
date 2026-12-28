# FAQ

[All chapters](../../README.en.md) / [Русский](../ru/notebooks.md)

## Getting started

<details>
<summary><strong>Do I need to train a model first?</strong></summary>

> Start with [the search exercise](01_service.md) if you can work with Python functions, dictionaries and sets. The first lab uses the standard library. The [evaluation notebook](../../lab/ollama.ipynb) uses recorded replies, so you can compare them without a GPU or an API key.

</details>

<details>
<summary><strong>What does the repository include?</strong></summary>

> The [search function](../../lab/desk.py), [Ollama client](../../lab/ask.py) and [evaluation runs](../../lab/README.en.md#ollama-results) are ready to use. The API, order lookups and ticket drafts are exercises you implement in your own project.

</details>

## Reading the results

<details>
<summary><strong>Why does the notebook show 21/24 when the report says 96.9%?</strong></summary>

> The notebook opens on the last 24 questions before tuning on that group. Both versions scored 21/24 with different mistakes. The [full report](../../lab/README.en.md#ollama-results) covers 96 questions after tuning. The final score of 93/96 includes cases used for debugging.

</details>

<details>
<summary><strong>Why was a question handed off after retrieval succeeded?</strong></summary>

> In [ask.py](../../lab/ask.py), check `model_status` first. A value of `handoff` means the model declined to answer. If the model chose `answered` and the application still handed off, `missing` identifies a detail absent from the article.

</details>

## Running the code

<details>
<summary><strong>How can I change the inputs in Colab?</strong></summary>

> In [Google Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb), choose Runtime, then Run all. A CPU is enough. The notebook labels are in Russian. Set `penalty` to 1 and rerun that cell to check whether the two versions tie.

</details>

<details>
<summary><strong>How do I run marimo locally?</strong></summary>

> GitHub shows the [marimo source](../../lab/explore_ollama.py) as plain Python. For the interactive notebook use Git and Python 3.11+. If you already cloned the repository, run just the last two commands from its root.
>
> ```bash
> git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
> cd ai-engineer-roadmap
> python -m pip install marimo
> python -m marimo run lab/explore_ollama.py
> ```
>
> Replace `run` with `edit` to modify cells. Keep the entire lab directory together.

</details>

---

[All chapters](../../README.en.md)
