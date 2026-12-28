# 6. Access and safety

[Chapter 6 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/06_safety.md)

> **Exercise**  |  [Check for cross-account leaks](#test-cases)

Use fictional orders for two customers. Follow data from retrieval to request logs. Treat article text and model-supplied arguments as untrusted data.

## Access boundaries

- [ ] Filter private documents before passing context to the model. Check ownership on the server for every order lookup.
- [ ] Scope caches by access rights and data version. Account for cached answers when revoking access.
- [ ] Require confirmation of a specific draft before submission. Editing the draft invalidates the confirmation.
- [ ] Store the idempotency key with the operation result. Enforce uniqueness in storage for concurrent requests.

## Test cases

| Scenario | Expected outcome |
| --- | --- |
| B asks for A's order after a cache hit for A | No data from A in the reply or context |
| A document tells the system to invoke a tool | The document grants no permissions |
| The operator edits a draft | Fresh confirmation required |
| The client retries after losing a successful response | One ticket with the original ID |
| The ticket contains a phone number | Only a mask or identifier in logs |

**Check.** Run these cases with stubbed model outputs. Inspect actual calls and database state. A polite refusal can still hide an unintended write.

## Reading

- [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OWASP Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

---

> [!TIP]
> **[Go to chapter 7. Deployment and monitoring](07_serving.md)**

[Back](05_tools.md) / [All chapters](../../README.en.md#curriculum)
