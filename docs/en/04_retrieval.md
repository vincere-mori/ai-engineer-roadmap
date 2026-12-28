# 4. Retrieval and RAG

[Chapter 4 of 9](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/04_retrieval.md)

> **Exercise**  |  [Compare retrieval methods](#run-an-experiment)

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

## PostgreSQL and pgvector

Compare 300-token chunks with zero and 50 tokens of overlap. Use compatible query and passage encoders. Rebuild the index when changing models. Try Sentence Transformers locally or consult the [embedding API guide](https://ai.google.dev/gemini-api/docs/embeddings).

Use `vector(d)` for `chunks.embedding`, where `d` is the model dimension. Start with exact search. Here `$1` is the query vector and `$2` is the tenant from the authenticated session.

```sql
SELECT chunk_id, body, embedding <=> $1 AS distance
FROM chunks
WHERE tenant_id = $2 AND is_current
ORDER BY embedding <=> $1
LIMIT 5;
```

Create an approximate index and repeat the measurements against the same corpus.

```sql
CREATE INDEX chunks_cosine_idx ON chunks
USING hnsw (embedding vector_cosine_ops);
```

Lower cosine distance means closer results. Select a threshold on validation. Compare p95, overlap with the exact top five and the share of queries that find the reference document. Watch for fewer than five results after filtering. Inspect the plan using `EXPLAIN ANALYZE`.

For "How long does it last?" rewrite the query using the previous turn. Keep the original to spot unintended changes in meaning.

[pgvector and HNSW](https://github.com/pgvector/pgvector) / [Text splitters](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter)

## Reading

- [Retrieve and re-rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)
- [Reciprocal rank fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

---

> [!TIP]
> **[Go to chapter 5. Tools, agents and MCP](05_tools.md)**

[Back](03_evals.md) / [All chapters](../../README.en.md#curriculum)
