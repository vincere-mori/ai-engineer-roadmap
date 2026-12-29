# Free resources

[Curriculum](../../README.en.md) / [Русский](../ru/resources.md) / [Lab](../../lab/README.en.md)

[FAQ](notebooks.md) / [Free books](#free-books)

Pick the row for the chapter you're working on. The [first exercise](01_service.md#run-a-search) only needs a Python cell. You can read the books below for free and work through the short exercises without a paid API.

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

## Free books

New to Python? Read [Think Python](https://allendowney.github.io/ThinkPython/) for free. Once you can write a function that loops over a list of dictionaries, try [the first exercise](01_service.md).

For retrieval, start with the RAG chapter. To test the assistant without a model, try Architecture Patterns with Python, chapter 3. These editions are free to read on author or publisher sites.

| Task | Book | Try this |
| --- | --- | --- |
| Retrieval | [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), EN | Read Information Retrieval and RAG. Replace overlap with TF-IDF and list questions where the top match changed. |
| Classification | [Natural Language Processing with Python](https://www.nltk.org/book/ch06.html), EN | Start with error analysis in chapter 6. Compare the features of two phrases routed to different queues. |
| Neural networks | [Dive into Deep Learning](https://d2l.ai/), EN | Find the attention chapter. Write down the query and key shapes for one head. |
| Offline tests | [Architecture Patterns with Python](https://www.cosmicpython.com/book/chapter_03_abstractions.html), EN | Read chapter 3 on boundaries. Replace the Ollama call with a fake and test a response cut off mid-JSON. |
| Service debugging | [Site Reliability Engineering](https://sre.google/sre-book/monitoring-distributed-systems/), EN | Read the four golden signals. Time retrieval and inference separately. How would you detect a queue before generation? |
| Interviews | [Machine Learning Interviews Book](https://huyenchip.com/ml-interviews-book/), EN | Use the design questions to practice explaining how to test a new retriever on past tickets. |

## Working without a GPU

Run [search](01_service.md#run-a-search) and the [topic classifier](../../lab/README.en.md#1-intent-routing) on CPU. The [notebook](../../lab/ollama.en.ipynb) compares recorded Qwen3 replies. For fresh queries, [Ollama](../../lab/README.en.md#ollama-results) can also run on CPU.

[First chapter](01_service.md) / [Track progress](../../PROGRESS.en.md)
