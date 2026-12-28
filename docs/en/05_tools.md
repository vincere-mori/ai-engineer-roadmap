# 5. Tools, agents and MCP

[Chapter 5 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/05_tools.md)

> **Exercise**  |  [Look up an order and draft a ticket](#build-two-tools)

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

## LangGraph and conversation memory

A customer asks "Check order 124" and then "When will it arrive?" The second turn omits the ID. Keep it in thread state and recheck access on every lookup.

| Node | Input | Next step |
| --- | --- | --- |
| Router | Question and current thread | Handbook, orders or clarification |
| Retrieval | Contextualized query | Reply with evidence or hand off |
| Orders | Order ID and session context | Reply or draft if delayed |
| Draft | Reason and order ID | Await confirmation or cancellation |

1. Define graph state, nodes and conditional edges. Start with fixed branches. Compare with ReAct, where the model chooses the next step after observing a tool result.
2. Pass user and tenant through `ToolRuntime`. Let the model select the order number. The session determines ownership.
3. Use a checkpointer for recovery by `thread_id`. Check thread ownership. Use persistent storage to survive process restarts.
4. Keep explicit long-term preferences such as language separate from messages. Support inspection and deletion.

**Test.** Pause before submission. Restart and resume the graph, then confirm once. A different conversation without an order ID should ask for clarification.

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) / [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) / [Tool context](https://docs.langchain.com/oss/python/langchain/tools)

## Reading

- [Function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [How agents work](https://huggingface.co/learn/agents-course/unit1/agent-steps-and-structure)
- [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)

---

> [!TIP]
> **[Go to chapter 6. Access and safety](06_safety.md)**

[Back](04_retrieval.md) / [All chapters](../../README.en.md#curriculum)
