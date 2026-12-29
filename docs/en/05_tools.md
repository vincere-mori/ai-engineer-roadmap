# 5. Tools and agents

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/05_tools.md)

> **Exercise** / [Decide which function to call](#three-turns-across-two-conversations)

A handbook can tell you how long a parcel stays in a locker. To find out whether order 123 has arrived, you need the order system. A function that the application can call at the model's request is called a tool.

## Three turns across two conversations

| Tool | What the server does |
| --- | --- |
| `get_order(order_id)` | Checks ownership and returns the current status |
| `draft_ticket(order_id, reason)` | Checks access and saves a draft for review |

Choose a function and its arguments for each message. You can also ask a follow-up question.

1. “Where's order 123?”
2. The same customer adds, “The courier never came. Can I file a complaint?”
3. In a new conversation, another customer asks, “Can I file a complaint about it?”

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Beside each message, write the order number and where it came from. Does the previous message belong to the same conversation?

</details>

<details>
<summary><strong>Compare the calls</strong></summary>
<p></p>

First call `get_order(123)`. In the same conversation you have enough information to call `draft_ticket(123, "Courier never arrived")`. Show the draft to the customer.

In the new conversation, ask for an order number. Carrying over 123 would expose another customer's order.

</details>

<details>
<summary><strong>Your project</strong> / Keep the order number between turns</summary>
<p></p>

Make two fictional orders in a dictionary or SQLite. Implement the two tools above. Store the current order separately for each conversation. Get the user's identity from the server session and check ownership on every call.

Replay the three messages. Expect two tool calls and one saved draft. Leave submission for chapter 6.

</details>

## When to try an agent

For a known sequence of steps, call the functions directly. Compare that code with an [agent](https://huggingface.co/learn/agents-course/unit1/agent-steps-and-structure) that picks the next step after seeing a tool result. It might ask for the complaint reason or prepare the draft immediately.

Run both versions on the same conversations. Count the calls needed to produce a correct draft. Set a step limit and a deadline. Three consecutive attempts to find the same missing order make a useful test case for stopping.

<details>
<summary><strong>Repeat the conversation with LangGraph</strong></summary>
<p></p>

Keep the order number, complaint reason and draft ID in graph state. Use a checkpointer between turns. Check who owns `thread_id` when opening a conversation, and supply the verified session through `ToolRuntime`.

Stop the process after saving a draft. On restart, the customer should see the same text and the database should still contain one draft.

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) / [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) / [Tool context](https://docs.langchain.com/oss/python/langchain/tools)

</details>

## Sharing tools with another client

The Model Context Protocol (MCP) lets a client discover tool descriptions and argument schemas through `tools/list` and invoke a tool through `tools/call`. Try the same two conversations over that interface. Keep the ownership check on the server.

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [Function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)

</details>

<details>
<summary><strong>Code review</strong> / Two clicks. How many drafts?</summary>
<p></p>

The `draft_ticket` call saves a ticket but the client times out and retries. Add an operation key. On the server, associate it with the user, parameters and result. In SQLite make the user and key pair unique and store it in the same transaction as the draft.

Identical retries must return the same ID. Reusing the key for another reason should raise a conflict. Different keys can create two tickets. Count the actual rows as well as reading the replies.

</details>

---

**[Chapter 6. Access and safety](06_safety.md)**

[Back](04_retrieval.md) / [All chapters](../../README.en.md#curriculum)
