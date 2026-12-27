# 4. Retrieval and RAG

[Curriculum](../../README.en.md) / [Русский](../ru/04_retrieval.md)

Retrieval-augmented generation (RAG) supplies documents alongside the question. Start with a changing delivery policy. Use 24 hours for the old locker code lifetime and 48 for the current one.

## Prepare the index

- [ ] Split the handbook by heading. Keep `article_id`, revision, validity interval, access controls and section URL.
- [ ] Compare section-based chunks with fixed token windows. Check whether conditions get separated from exceptions.
- [ ] Restrict search to authorized documents valid for the requested date. Remove deleted articles from the index and cache.

## Run an experiment

| Variant | What to check |
| --- | --- |
| Keyword search or BM25 | Exact service names and codes |
| Embeddings and nearest neighbors | Paraphrases and questions in another language |
| Reciprocal rank fusion (RRF) | Which questions only one method finds |
| Reranking | Whether Hit@3 gains justify extra latency |

Measure Hit@3 and retrieval time first. Feed the best passages to the generator. Link each claim to a passage. Hand off conflicting current policies to support.

**Check.** Change the policy, reindex and repeat the question. Show which document won, what the model saw and why the old answer disappeared.

## Reading

- [Retrieve and re-rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)
- [Reciprocal rank fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

---

[3. Evaluation](03_evals.md) / [Curriculum](../../README.en.md) / [5. Tools, agents and MCP](05_tools.md)
