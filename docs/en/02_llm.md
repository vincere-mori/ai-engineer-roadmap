# 2. Language models

[Chapter 2 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/02_llm.md)

> **Exercise**  |  [Validate a model response](#build)

A language model predicts the next token given the context. You decide which evidence it gets, which outputs to accept and when to end a request.

## Learn

- [ ] Tokenization, context window, attention and output limit.
- [ ] System instructions, user input, examples and source documents.
- [ ] Temperature, streaming, interrupted connections and model refusals.
- [ ] JSON Schema and application-level validation.

## Build

Ask when a locker code expires. Supply only the `locker` article and request an answer in the customer's language. Allow two states, `answered` and `handoff`.

```json
{"status":"answered","answer":"The code lasts 48 hours.","source":"locker"}
```

Start with recorded responses. Then connect an available model via API or a local server. Record the model version, prompt template and token counts.

1. For `answered`, require a nonempty reply and a source ID from the supplied set.
2. For `handoff`, require `source: null`. Let the application supply the message.
3. Handle timeouts, provider refusals and truncated JSON separately. Never return a partial object as a complete reply.

**Check.** Replace "48 hours" with "24 hours" while keeping the correct source ID. The schema still passes. The next chapter covers checking the facts.

## From a dictionary to a typed reply

Start with the [local client](../../lab/ask.py). It attaches the source in code. For the API, define a Pydantic union discriminated by `status`. Require a real source for `answered` and a null one for `handoff`. Validate the ID against retrieved results.

Move the instruction into a LangChain template. Compose `prompt | model | parser` with LCEL. Run both versions on identical queries and compare cost and parsing failures.

## Reading

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
- [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)

---

> [!TIP]
> **[Go to chapter 3. Evaluation](03_evals.md)**

[Back](01_service.md) / [All chapters](../../README.en.md#curriculum)
