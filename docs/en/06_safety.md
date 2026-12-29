# 6. Access and safety

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/06_safety.md)

> **Exercise** / [Check who can see a cached order](#read-the-request-log)

A cache saves a previous result so the next request can skip a database read. Imagine the cache key contains only the order number. What happens when the next person to request that number is a different customer?

## Read the request log

Order 123 belongs to Ana. Here's the log from a test system.

```text
10:01  Ana   Order 123   Access granted. Saved result in cache.
10:02  Ben   Order 123   Returned cached result.
```

Ben sees “Order not found.” Is that enough to pass the test?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Trace the order data from the cache to the final message. Which parts of that journey are missing from the log?

</details>

<details>
<summary><strong>What to check behind the screen</strong></summary>
<p></p>

The log doesn't tell us whose record the server read or what it sent to the model. If the model received Ana's address, the system has already disclosed it. Inspect the authorized record IDs and the model input in a test using fictional data.

Now try a user who had access, opened the order and then lost access. A cached result must respect the new permissions.

</details>

<details>
<summary><strong>Your project</strong> / Handle access changes and retries</summary>
<p></p>

Use the [two test accounts](05_tools.md#three-turns-across-two-conversations) to request the same order. Filter documents before including them in the prompt. Check the user's current access and the data version on cache reads.

Let customers confirm a specific version of a draft. If the reason or address changes, show the new text for approval.

A connection can fail after the server saves a ticket but before the client receives its number. Give the operation an idempotency key. A retry reuses the key. Bind it to the user and request details on the server, and enforce uniqueness in the database.

</details>

## Checks worth keeping

Write one test each for switching accounts, resubmitting a request and logging. Say what you’ll inspect after each request.

<details>
<summary><strong>Compare with the test cases</strong></summary>
<p></p>

| Scenario | What to verify |
| --- | --- |
| Ben requests Ana's cached order | No data from Ana reaches the response or model context |
| An article tells the model to call a tool | Text in a document can't grant permission |
| An operator edits a draft | The revised text needs fresh confirmation |
| A retry follows a successful write | One ticket with the original ID |
| A message includes a phone number | The log contains a masked value or reference ID |

</details>

Use recorded model responses for these checks. Inspect both the call log and the final database state. A friendly error message can hide a second ticket.

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OWASP Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

</details>

<details>
<summary><strong>Code review</strong> / Who checks permission on a cache hit?</summary>
<p></p>

Use two dummy accounts. Let Anna read her own order, warm the cache, switch to Boris and request it again. Now revoke Anna's access and retry from her original session.

Instrument the order read and the context sent to the model. For both denials, private fields must stay out of model requests and logs. Adding the user to the cache key alone won't handle revoked access. Check the current permission on the server first.

</details>

---

**[Chapter 7. Deployment and monitoring](07_serving.md)**

[Back](05_tools.md) / [All chapters](../../README.en.md#curriculum)
