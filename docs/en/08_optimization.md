# 8. Model selection and tuning

[Curriculum](../../README.en.md) / [Русский](../ru/08_optimization.md)

Review errors before adding compute. If retrieval returned an outdated policy, check dates and indexing. If the right fact was present, investigate generation.

## What to compare

| Observation | Experiment | Measure |
| --- | --- | --- |
| Ticket reasons get confused | Add borderline examples | Macro F1 and confusion matrix |
| Recurring errors with consistent labels | Train a small LoRA adapter | Held-out F1 change |
| Most cases are simple | Route some queries to a smaller model | Cost per resolution and escalation rate |
| Local inference runs out of memory | Quantize weights and limit context | Peak memory, p95 and quality loss |

## Build

- [ ] Freeze the test set. Compare a short instruction with a few-shot prompt. Keep test paraphrases out of the prompt.
- [ ] If you can train LoRA, freeze base weights, train an adapter and save the run configuration. Compare with your best prompt.
- [ ] For APIs, price input and output tokens separately. For self-hosting, count machine time including idle periods. Record the price source and date.
- [ ] For image work, add damaged parcel labels. Compare OCR and a multimodal model on exact ID matches. Evaluate unreadable labels separately.

**Check.** Select a release and explain what request volume or error pattern would change your choice.

## Reading

- [PEFT LoRA](https://huggingface.co/docs/peft/en/package_reference/lora)
- [vLLM](https://docs.vllm.ai/en/latest/)
- [Multimodal chat templates](https://huggingface.co/docs/transformers/en/chat_templating_multimodal)

---

[7. Deployment and monitoring](07_serving.md) / [Curriculum](../../README.en.md) / [9. Portfolio and interviews](09_portfolio.md)
