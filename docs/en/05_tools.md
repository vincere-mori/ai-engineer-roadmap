# 5. Tools, agents and MCP

[Curriculum](../../README.en.md) / [Русский](../ru/05_tools.md)

A handbook can answer "How long do you keep parcels?" For "Where is my order?" you need an order lookup. Start with two explicit routes in code.

## Build two tools

| Call | Application check | Result |
| --- | --- | --- |
| `get_order(order_id)` | Customer has access to the order | Status and update time |
| `draft_ticket(order_id, reason)` | Order is accessible and reason is allowed | Unsent draft |

- [ ] Describe arguments with JSON Schema. Take the user identity from the server session.
- [ ] The model proposes a call. Code checks the name, arguments and access, executes the function and returns the result to the model.
- [ ] Distinguish missing data from timeouts. Never infer a status when the service is down.
- [ ] Cap time, steps and retries. Stop repeated calls that yield no new information.

## When to use an agent

Compare a fixed workflow with an agent that picks its own steps for "Check my order and draft a ticket if it's late." Give both the same mock responses. Measure task success, redundant calls and latency.

To practice MCP, expose order lookup on a local server. Discover it via `tools/list` and invoke it via `tools/call`. Keep authorization in the order service.

**Check.** The trace explains why a draft was created. Delivered orders produce no draft.

## Reading

- [Function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)

---

[4. Retrieval and RAG](04_retrieval.md) / [Curriculum](../../README.en.md) / [6. Access and safety](06_safety.md)
