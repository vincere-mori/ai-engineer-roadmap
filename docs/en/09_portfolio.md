# 9. Portfolio and interviews

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/09_portfolio.md)

> **Exercise** / [Write up a change you can defend](#show-a-tradeoff)

I'd put one request, the actual reply and the command to reproduce it near the top of a project's README. A reader can try that before deciding whether to dig into the code. If the demo requires paid credentials, include a few saved examples.

## Show a tradeoff

Use the search experiment from [chapter 1](01_service.md). Show one question that benefited from the new threshold and one that got worse. Include the before and after replies and a test that would catch a repeat of the mistake.

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Put the two runs side by side. Find a single question where the decisions differ. Hide the overall score. What would you tell a teammate about this case?

</details>

<details>
<summary><strong>Example using just the short exercises</strong></summary>
<p></p>

“I compared two search thresholds on ten support questions. Raising the minimum from one word to two improved the score from 7/10 to 9/10. Search stopped returning a code policy for a question about renting a locker, but missed a valid question that used the word PIN.”

Include [the ten questions](../../lab/cases.jsonl) and the command `python lab/evaluate.py`. For your own explanation, try `q08`. Why would the words in that request lead to the returns article?

</details>

<details>
<summary><strong>Your project</strong> / Prepare a demo</summary>
<p></p>

Trace one request from the API to the response. Mark where access is checked, what leaves the server and who authorizes ticket submission. Stop the local model server during the demo and show what the client sees.

Include a command that runs in a clean environment, a small sanitized dataset and an [experiment log](../../PROGRESS.en.md). Distinguish the baseline, tuned results and any fresh evaluation. For speed comparisons, record hardware, request lengths and concurrency.

</details>

## Try a mock interview

Answer aloud, then open the notes. Hit@3 measures how often a relevant document appears among the first three search results.

<details>
<summary><strong>Hit@3 improved. Why are more customers asking for a person?</strong></summary>
<p></p>

Check what actually reaches the model after truncation. Look for conflicting policy versions. Supply the right passage manually and compare answer and handoff rates by question type.

</details>

<details>
<summary><strong>How would you avoid a second ticket after a timeout?</strong></summary>
<p></p>

Retry with the same operation key. Check the owner and request details, then return the stored result or the operation's current state. If another system creates the ticket, use its deduplication mechanism or check its status before retrying.

</details>

<details>
<summary><strong>Token prices dropped by half. Why did the bill go up?</strong></summary>
<p></p>

Compare prompt length, number of steps, retries, traffic and resolution rate. Divide the cost of every attempt by the number of solved cases.

</details>

Ask someone to run the demo from your README. If you had to send them a missing command, put it next to the example.

<details>
<summary><strong>Code review</strong> / What would you show in an interview?</summary>
<p></p>

Give a teammate a clean checkout and one question that regressed. Can they find both replies and identify the first stage where the runs diverged?

Include a run command, handbook version, sanitized request and a reproducing test. Use the [release review](review.md) to explain how fixing 13 mistakes can yield just 10 extra points. Finish the demo by rolling back one change.

</details>

---

**[Review your answers and record the results](../../PROGRESS.en.md)**

[Back](08_optimization.md) / [All chapters](../../README.en.md#curriculum)
