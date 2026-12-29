# 2. Working with a language model

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/02_llm.md)

> **Exercise** / [Decide when to hand off a question](#two-questions-about-one-code)

When a handbook entry is one sentence long, quoting it is easy. The harder question is whether that sentence answers what the customer asked. That's the decision we'll give a large language model (LLM).

## Two questions about one code

Read the whole article first. *The locker code expires in 48 hours.* Which question can you answer from that sentence alone?

```text
How long is my locker code valid?
How many times can a locker code be used?
```

Write a reply for each customer or a question you would pass to support.

<details>
<summary><strong>Compare Qwen3 replies in the notebook</strong></summary>
<p></p>

Compare the two replies to the second question (`q18`). Both runs are recorded, so you can leave Ollama off.

- **[Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb)**. Set `dataset = "Original"` and `position = 18`, then click **Run all**.
- In [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm), choose **Original**, then select `q18` under **Question**.

[How to save your work](notebooks.md#saving-your-work)

</details>

<details>
<summary><strong>Hint</strong></summary>
<p></p>

For each question, underline the exact words you could quote in your reply. Would you need to add anything the article never says?

</details>

<details>
<summary><strong>Compare your answers with the first run</strong></summary>
<p></p>

The first customer wants a duration. Answer with the 48-hour rule. The second wants a usage limit. The same article comes up, but the handbook never says how many times the code works.

In [case q18](../../lab/README.en.md#four-original-errors), the original assistant made up a one-use limit. The revised version hands the question to support.

</details>

## What the model sees

The [Ollama client](../../lab/ask.py) sends the question, the selected article and a short description of its scope to the model. The model returns a decision.

```json
{"status": "answered"}
```

The other allowed status is `handoff`. If search finds nothing, the application skips the model. If the model says `answered`, the application checks for missing details before quoting the article and attaching its source.

<a name="ollama"></a>

<details>
<summary><strong>Try both questions with a local model</strong></summary>
<p></p>

Install [Ollama](https://docs.ollama.com/quickstart) and start the local server. From the [project root](01_service.md#build), run these commands. The first one downloads the weights.

```bash
ollama pull qwen3:1.7b
python lab/ask.py "How long is my locker code valid?"
python lab/ask.py "How many times can a locker code be used?"
```

Compare `model_status` with the final `status`. If they disagree, look at `missing`. If `model_status` is absent, search didn't find a suitable article.

</details>

<details>
<summary><strong>Your project</strong> / Catch a valid JSON response with the wrong answer</summary>
<p></p>

For longer articles you might want a short summary. In the [API from chapter 1](01_service.md#build), use Pydantic to describe two response types. An `answered` reply needs text and a source that search actually returned. A `handoff` has a null source and a message supplied by your application.

```json
{"status": "answered", "answer": "The code lasts 24 hours.", "source": "locker"}
```

This object can pass all those checks. Write a test that catches the incorrect duration. Feed the JSON directly into the handler so the test works without a model. Try a timeout and a reply that ends halfway through a string too.

</details>

<details>
<summary><strong>What changes with a long conversation?</strong></summary>
<p></p>

Measure the tokens used by instructions, chat history, the new question and retrieved text. Leave room for the reply. If the JSON ends abruptly, check the model's stop reason.

To try LangChain, run the same questions through `prompt | model | parser`. Keep the model, temperature and examples fixed. Which implementation makes it easiest to locate a failed step?

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
- [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)

</details>

<details>
<summary><strong>Code review</strong> / The JSON parses. Is it safe to answer?</summary>
<p></p>

Stub Ollama in a test. Return `{"status": "answered"}` for the question about allowed attempts. Then try an unknown status and truncated JSON.

Exercise the [client](../../lab/ask.py) with all three. Record the model decision and the final application action separately. A valid payload doesn't tell you whether the article supports an answer. Define how to handle malformed or unknown output without inventing a policy.

</details>

---

**[Chapter 3. Evaluating replies](03_evals.md)**

[Back](01_service.md) / [All chapters](../../README.en.md#curriculum)
