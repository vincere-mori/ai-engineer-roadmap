# Free resources

[Curriculum](../../README.en.md) / [Русский](../ru/resources.md) / [Lab](../../lab/README.en.md)

The reading material is free. A CPU is enough for the first two exercises. Paid APIs, rented GPUs and hosted platforms are optional.

## Weekly guide

| Weeks | Reading | Exercise |
| --- | --- | --- |
| 1 | [Python](https://docs.python.org/3/tutorial/) and [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/) | Check three responses with a test client |
| 2-3 | [LLM course](https://huggingface.co/learn/llm-course/chapter1/1) and [Pydantic](https://docs.pydantic.dev/latest/concepts/models/) | Compare tokenization of two phrases and validate JSON |
| 4 | [Evaluation guide](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Split development and final test cases |
| 5-6 | [Advanced RAG](https://huggingface.co/learn/cookbook/en/advanced_rag) and [pgvector](https://github.com/pgvector/pgvector) | Compare exact retrieval with HNSW |
| 7 | [Agents course](https://huggingface.co/learn/agents-course/unit0/introduction) and [MCP course](https://huggingface.co/learn/mcp-course/unit0/introduction) | Build a read-only tool |
| 8 | [OWASP](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Check permissions with two test accounts |
| 9-10 | [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/) and [Langfuse](https://langfuse.com/docs/evaluation/overview) | Find a slow span |
| 11 | [LoRA](https://huggingface.co/docs/peft/en/package_reference/lora) | Identify errors that fine-tuning could fix |
| 12 | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | Compare your project with its final project criteria |

## Working without a GPU

Start with [search](../../lab/desk.py) and [classification](../../lab/intents.py). Use recorded responses as in the [tests](../../lab/test_ask.py) for format checks, retries and error handling. Evaluate writing quality separately using real model outputs.

[First chapter](01_service.md) / [Track progress](../../PROGRESS.en.md)
