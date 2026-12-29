# FAQ

[All chapters](../../README.en.md#curriculum) / [Русский](../ru/notebooks.md)

[Running the code](#running-the-code) / [Saving your work](#saving-your-work) / [Coding exercises](#coding-exercises) / [Reading the results](#reading-the-results)

## Getting started

<details>
<summary><strong>Should I study ML first?</strong></summary>
<p></p>

> For [chapter 1](01_service.md), you need Python functions, sets and dictionaries. Chapter 2 introduces JSON replies. If you want a refresher, try the [duplicate orders exercise](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/01_foundations.md#duplicate-orders).

</details>

<details>
<summary><strong>What do I build myself?</strong></summary>
<p></p>

> The repository includes [search](../../lab/desk.py), the [Ollama client](../../lab/ask.py) and [saved answers](../../lab/ollama.en.ipynb). That's enough for every short exercise.
>
> For a working service, start with the [FastAPI handler](01_service.md#build) and add order lookups, conversation state and ticket drafts as you go.

</details>

<details>
<summary><strong>Can I skip the GPU and API keys?</strong></summary>
<p></p>

> Yes. The first search runs on plain Python. The [evaluation notebook](../../lab/ollama.en.ipynb) reads saved replies. Install [Ollama](../../lab/README.en.md#reproduce) when you want to ask new questions locally.

</details>

<details>
<summary><strong>I already write Python. Where are the harder exercises?</strong></summary>
<p></p>

> Start with the [exception to a return policy](04_retrieval.md#will-the-exception-fit). Then [measure latency with retries](07_serving.md#latency-after-retries) and [decide whether to run a pilot](08_optimization.md#can-we-start-a-pilot). For interview practice, [review three conversations](review.md#read-three-conversations).

</details>

<details>
<summary><strong>How do I turn this into a 12-week project?</strong></summary>
<p></p>

> Allow about 6-8 hours a week for the [12-week plan](resources.md#weekly-guide). Start with [one FastAPI request](01_service.md#build). Follow **Your project** in each chapter, adding to the same service. Keep a test or a sample request in your [log](../../PROGRESS.en.md).

</details>

## Running the code

<details>
<summary><strong>How do I check my code?</strong></summary>
<p></p>

> In [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb), choose **Run all** once. Replace `return None` in an exercise and press `Shift+Enter` twice. After each edit, rerun both the function and its check.
>
> In [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm), wait for Python to load. Replace `return None` and press `Ctrl+Enter` in the function cell. The check updates automatically. You can open the hint and the solution separately.
>
> The same shortcut works in a local `marimo edit` session. If the cells are still dimmed, click the yellow run button at the bottom right.

</details>

<details>
<summary><strong>How do I change the error cost?</strong></summary>
<p></p>

> [Open Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb) and choose **Runtime**, then **Run all**. In **What does a mistake cost?**, change `penalty` from 3 to 1 and rerun that cell. On **First pass** the two versions should now tie.

</details>

<details>
<summary><strong>How do I run marimo locally?</strong></summary>
<p></p>

> You'll need Git and Python 3.11 or later. If you already cloned the repository, run just the last two commands from its root.
>
> ```bash
> git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
> cd ai-engineer-roadmap
> python -m pip install marimo
> python -m marimo edit lab/explore_ollama_en.py
> ```
>
> Keep the whole lab directory, including `runs`. The slider reads saved results, so you can leave Ollama off. Use `run` for a read-only view. [View the Python source](../../lab/explore_ollama_en.py).

</details>

<details>
<summary><strong>Why can't Colab reach my Ollama server?</strong></summary>
<p></p>

> In a hosted notebook, `127.0.0.1` points to the remote machine running the notebook. To ask your own questions, follow the [local instructions](02_llm.md#ollama) on the machine running Ollama.

</details>

## Saving your work

<details>
<summary><strong>How do I pick up where I left off in Colab?</strong></summary>
<p></p>

> Sign in to [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb) and choose **File** >> **Save a copy in Drive**. Edit the copy and reopen it from Drive next time. The chapter link always opens the original exercise.
>
> After a runtime reset, your saved code is still there. Use **Runtime** >> **Run all** to recreate the variables.

</details>

<details>
<summary><strong>How do I keep a copy of my solutions in molab?</strong></summary>
<p></p>

> Reloading the **WebAssembly** preview clears your edits. Keep your work open and use a new tab for [the original notebook](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm).
>
> 1. If you have a molab account, click **Sign In**, then **Fork** in the top right.
> 2. Work in your copy. If you started in the preview, paste each function into its matching cell and press `Ctrl+Enter` to check it.
> 3. Bookmark your copy. The roadmap link always opens the original notebook.
>
> No account? Follow the [local marimo instructions](#running-the-code) to open `lab/explore_ollama_en.py` on your computer. Paste your functions into the matching cells and press `Ctrl+S`.

</details>

## Coding exercises

[Exercises 4-6 in Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb#scrollTo=pack_context-task) / [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm)

The last three functions are `pack_context`, `request_p95`, `release`. Complete exercise 5 before `release`. In Colab, start with **Run all**.

<details>
<summary><strong>How do I run the same exercises locally?</strong></summary>
<p></p>

> Start with Git and Python 3.11 or newer. Clone the project once.
>
> ```bash
> git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
> cd ai-engineer-roadmap
> ```
>
> Open [lab/practice.py](../../lab/practice.py) and replace `raise NotImplementedError` in the function for the [first exercise](04_retrieval.md#will-the-exception-fit). Save the file and run its checks.
>
> ```bash
> python lab/check_practice.py Context
> ```
>
> Run tests from the `ai-engineer-roadmap` directory. For the other exercises replace `Context` with `Latency` or `Release`. Omit the name to check all three groups.

</details>

<details>
<summary><strong>Why are the tests green before I’ve written anything?</strong></summary>
<p></p>

> `python -m unittest discover -s lab` checks the finished examples. Run `python lab/check_practice.py Context` for your code. A `NotImplementedError` names a function you still need to fill in. For an `AssertionError`, find the failing method in [the tests](../../lab/check_practice.py) and compare its inputs and expected output with yours.

</details>

<details>
<summary><strong>When am I ready for the next chapter?</strong></summary>
<p></p>

> Change one input and predict the result before you run it. What happens to p95 when the same attempt gets logged twice? Add a test and link it in your [log](../../PROGRESS.en.md). If you needed the solution, try writing the function again tomorrow.

</details>

## Reading the results

<details>
<summary><strong>Search worked. Why the handoff?</strong></summary>
<p></p>

> Finding a relevant article doesn't guarantee it answers the question. The [locker policy](02_llm.md#two-questions-about-one-code) gives a duration, but no usage limit.
>
> Check `model_status`. If it's missing in the current client, search found no article. If it's `handoff`, the model declined. If it's `answered` but the final status is `handoff`, inspect `missing` for the detail the filter couldn't verify.

</details>

<details>
<summary><strong>Why 96.9% in the report but 21/24 here?</strong></summary>
<p></p>

> The [full report](../../lab/README.en.md#ollama-results) covers 96 questions after tuning. The notebook opens on **First pass**, the last 24 questions before those errors informed the next fix. Both versions scored 21/24.
>
> Switch to **After review** to see the same questions after the fix. You'll need fresh questions to estimate performance on unfamiliar requests.

</details>

---

[All chapters](../../README.en.md#curriculum)
