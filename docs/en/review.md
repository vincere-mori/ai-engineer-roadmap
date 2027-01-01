# Accuracy went up. Who got a worse answer?

[Chapters](../../README.en.md#curriculum) / [Русский](../ru/review.md) / [Code](../../lab/review.py)

The new assistant ships tomorrow. Support wants to see the questions that used to get an answer but would now land in their queue. Can you give them the actual conversations?

Use the [saved Qwen3 runs from Ollama](../../lab/README.en.md#ollama-results). We're comparing two versions of the whole system on 96 questions already used for tuning.

## Match the runs

Support charges one point for an unnecessary handoff and three for an unsupported answer. Use the table to calculate the number of correct decisions and the total loss for each run.

| Change | Questions |
| --- | ---: |
| Correct decision and source in both runs | 80 |
| Unnecessary handoff became a correct answer | 10 |
| Unsupported answer became a correct handoff | 3 |
| Previously credited answer became an unnecessary handoff | 3 |

<details>
<summary><strong>Hint</strong></summary>
<p></p>

For each row, write down how many correct decisions and how much loss it contributes to each version. Remember the cases both versions got right.

</details>

<details>
<summary><strong>Check the numbers on all 96 questions</strong></summary>
<p></p>

![80 correct decisions in both runs, 13 fixes and 3 new errors.](../../assets/review.en.svg)

The score went from 83 to 93. Charge one point for an unnecessary handoff and three for an unsupported answer. Loss drops from 19 to 3. These are example weights. Ask your support team how long each kind of mistake takes to fix.

</details>

<details>
<summary><strong>Run the check on the saved answers</strong></summary>
<p></p>

Run these commands from the repository root with Python 3.11 or later. You don't need a model server.

```bash
python lab/review.py
python -m unittest discover -s lab
```

[review](../../lab/review.py) matches rows by ID. Shuffle one run and the result should stay the same. Change an expected source and the comparison should stop.

</details>

## Read three conversations

| ID | Question | Logs |
| --- | --- | --- |
| c02 | Will the code work after 60 hours? | [Before](../../lab/runs/check-before.json) / [After](../../lab/runs/check-after.json) |
| c08 | Can I print the return label myself? | [Before](../../lab/runs/check-before.json) / [After](../../lab/runs/check-after.json) |
| u04 | Does the code expire in 24 hours? | [Before](../../lab/runs/unseen-before.json) / [After](../../lab/runs/unseen-after.json) |

Find each ID with Ctrl+F. Compare `expected`, `retrieved`, `model_status` and `status` in the new run. Would you change retrieval?

<details>
<summary><strong>Where the answer went missing</strong></summary>
<p></p>

Search found the right article all three times. The model chose `handoff` before the final evidence check. I'd look at the instructions and examples involving numbers first.

Read the old answer to `u04`. The customer asked about 24 hours. The assistant said *Yes, the locker code expires in 48 hours.* The source was right. The first word contradicted the rest of the answer. Our metric gave it full credit.

![The check accepted 48 hours but missed that “yes” confirms 24.](../../assets/u04.en.svg)

Add a separate judgment for meaning. Accept “No, it expires in 48 hours.” Reject any answer agreeing with 24 hours, even if it also mentions 48. Keep both scores so the original report stays reproducible.

</details>

## Make the release call

Decide who should see the new version tomorrow. Which example would you take to the support meeting to defend that decision?

<details>
<summary><strong>One release decision</strong></summary>
<p></p>

I'd run the candidate alongside the old version without showing its answers to customers. Both versions scored 11 out of 13 on locker questions, but they missed different ones. The topic average hides that change.

</details>

**Your part of the review**

1. Ask a teammate for fresh questions about deadlines and returns. Agree on acceptable answers in advance. Keep paraphrases together and set aside the final set until the end.
2. Change one thing in the [client](../../lab/ask.py). Match by ID, read every changed reply and measure the share sent to a human. Compare latency and cost under the same load.
3. Write down when the on-call engineer should stop the rollout. One confirmed disclosure of someone else's order would be enough. Explain how to revert the version, disable the affected tool and test the rollback with dummy accounts.

[Check order access](06_safety.md) / [Investigate latency](07_serving.md) / [Record your decision](../../PROGRESS.en.md)
