# 8. Choosing a model

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/08_optimization.md)

> **Exercise** / [Compare cost per resolved request](#the-cost-of-a-resolution)

A cheap model can make support more expensive if most customers still need an agent. To estimate the cost of an automated resolution, count what you spent on every attempt, including unsuccessful ones, then divide by the number of cases solved without an operator.

## The cost of a resolution

Each model handled 1,000 cases, with exactly one request per case in this example. The costs are illustrative.

| Model | Total spend | Resolved without an operator |
| --- | ---: | ---: |
| A | 600 RUB | 300 |
| B | 900 RUB | 750 |

Which model costs less per request? Would you pick the same one if you paid attention to cost per resolution?

Now 200 customers ask B one follow-up each, at 0.90 RUB per extra request. B still resolves the same number of cases. What does each resolution cost now?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

A customer sends one request and ends up calling support. Which count goes up, total requests or cases resolved by the assistant?

</details>

<details>
<summary><strong>Check the two rates</strong></summary>
<p></p>

A costs 0.60 RUB per request and B costs 0.90. Per resolution, A costs `600 / 300 = 2` RUB and B costs `900 / 750 = 1.20` RUB.

Decide what counts as a resolution before the experiment. If the customer asks twice and still needs an agent, I'd count both attempts as costs and give the system no credit for resolving the issue.

The follow-ups cost another `200 * 0.90 = 180` RUB. B now costs `1080 / 750 = 1.44` RUB per resolution.

</details>

<details>
<summary><strong>Your project</strong> / Compare two prompts</summary>
<p></p>

Take the [questions you set aside](03_evals.md) and compare a short instruction with a version that includes borderline examples. Draw the examples from a different set. Keep the model and handbook fixed. Record resolution rate, p95 latency and total cost.

For an API, price input and output tokens separately at the rates on the test date. Include idle time on rented machines. For a laptop experiment, wall time and peak memory may be enough.

</details>

## Choose the next experiment

| Failure you observed | What to try |
| --- | --- |
| Replies quote an expired policy | Check document versions in the index |
| Two intent labels keep getting confused | Review their definitions and compare F1 for each class |
| The model runs out of memory | Try a shorter context or quantization, then measure quality again |
| A receipt photo contains a reference number | Compare OCR and a multimodal model on exact field matches |

<a name="lora"></a>

<details>
<summary><strong>When would I try LoRA?</strong></summary>
<p></p>

Once the labels are stable and you have enough examples of a recurring mistake, freeze the base weights and train a small adapter. Keep the training settings. Compare it with the best prompt on the same held-out examples, including easy cases the original already got right.

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [PEFT LoRA](https://huggingface.co/docs/peft/en/package_reference/lora)
- [vLLM](https://docs.vllm.ai/en/latest/)
- [Multimodal chat templates](https://huggingface.co/docs/transformers/en/chat_templating_multimodal)

</details>

<details>
<summary><strong>Code review</strong> / What do retries do to your budget?</summary>
<p></p>

You received 100 tickets and resolved 80. Each model call costs two units. The log contains 100 initial attempts and 20 retries. What did one resolution cost?

Total spend is 240, or 3 per resolution. Group attempts by ticket ID. Counting a retry as another resolved ticket makes the less reliable service look cheaper. Add human support time as a separate cost.

</details>

---

**[Chapter 9. Portfolio and interviews](09_portfolio.md)**

[Back](07_serving.md) / [All chapters](../../README.en.md#curriculum)
