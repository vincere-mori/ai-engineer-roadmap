# 4. Retrieval and RAG

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/04_retrieval.md)

> **Exercise** / [Find the exception to a return policy](#the-missing-paragraph)

A long handbook rarely fits into a single useful answer. Retrieval-augmented generation (RAG) looks up passages and sends them to a language model along with the question. The choice of passages matters most when the rule has exceptions.

## The missing paragraph

A customer asks, “I opened the box my headphones came in. Can I take them back to a pickup point?” The fictional handbook has three entries.

1. Customers may return purchases to any pickup point within 14 days.
2. For headphones in opened packaging, arrange a return through a support agent in chat.
3. The app lists opening hours for each location.

Search returned only the first entry. Which passage would you add? Write a one-sentence reply before reading the answer.

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Imagine the customer never opened the box. Which passage explains why that detail might change your reply?

</details>

<details>
<summary><strong>Compare your reply</strong></summary>
<p></p>

“Since you've opened the box, please contact support in chat to arrange the return.” The second passage supplies the exception. The general rule alone gives the assistant no reason to suspect one exists.

</details>

## Will the exception fit?

You have 80 tokens left. The return policy costs 60, the headphones exception another 30. A standalone passage farther down the list costs 20. What reaches the model?

**[Solve in Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.en.ipynb#scrollTo=pack_context-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama_en.py/wasm) / exercise 4 `pack_context`

<details>
<summary><strong>Implement <code>pack_context</code> and run the tests</strong></summary>
<p></p>

Implement `pack_context(ranked, chunks, budget)`. Search has already ordered the IDs in `ranked`. Each entry in `chunks` maps an ID to `(token_count, required_next_id)`. A value of `None` ends the chain.

Visit candidates in rank order. Take a passage only with its entire chain. If an ID is missing or the chain won't fit, skip that candidate and try the next one. Return the IDs in insertion order. Never charge twice for a shared passage. On a cycle, stop before the repeated ID and include each passage once.

To [work locally](notebooks.md#coding-exercises), edit [lab/practice.py](../../lab/practice.py) and run this from the project root.

```bash
python lab/check_practice.py Context
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Build a temporary list for one chain. When is it safe to spend the tokens? What if two policies rely on the same exception?

</details>

<details>
<summary><strong>Check the code and interpret the result</strong></summary>
<p></p>

```python
def pack_context(ranked, chunks, budget):
    result = []
    used = set()
    for start in ranked:
        group = []
        visited = set()
        cost = 0
        key = start
        while key is not None and key not in used and key not in visited:
            if key not in chunks:
                break
            visited.add(key)
            group.append(key)
            size, key = chunks[key]
            cost += size
        else:
            if cost <= budget:
                result.extend(group)
                used.update(group)
                budget -= cost
    return result
```

![The rule and exception need 90 tokens together. With 80 available, only the 20-token passage fits.](../../assets/context.en.svg)

With 80 tokens only the third passage fits. With 90 the policy and its exception fit. If that third passage only lists opening hours, should the assistant answer a return question? Test that decision separately.

</details>

</details>

<details>
<summary><strong>Your project</strong> / Split a handbook without losing exceptions</summary>
<p></p>

Choose a page with a rule and a qualification. Split at headings. Store the heading, URL, document version and effective date with each passage. Print exactly what the model receives.

If the exception went missing, try including the neighboring paragraph. Check whether the answer now mentions the opened box and how much longer the context got.

</details>

## When embeddings help

A part number is a good candidate for exact matching. “My parcel hasn't arrived” and “delivery delays” share little wording. Embeddings represent a passage as numbers so you can compare texts with similar meanings.

1. Collect both kinds of question and mark the right passages. Start with BM25, a word-based ranking method. Count how often the right passage appears in the first five results.
2. Repeat with embeddings. Keep a few queries where each method wins.
3. If the methods complement each other, combine their ranked lists with reciprocal rank fusion. Try a reranker that reads each query and candidate together.

Check the final answers too. Getting the exception into the top five doesn't mean the model used it.

<a name="pgvector"></a>

<details>
<summary><strong>Try exact and approximate searches with PostgreSQL and pgvector</strong></summary>
<p></p>

Assume a `chunks` table with an `embedding` column of type `vector(d)`, where `d` matches the embedding dimension. Run the exact query before creating an approximate index. Bind `$1` to the question vector and `$2` to the organization ID from the verified session.

```sql
SELECT chunk_id, body, embedding <=> $1 AS distance
FROM chunks
WHERE tenant_id = $2 AND is_current
ORDER BY embedding <=> $1
LIMIT 5;
```

Lower cosine distance means a closer match. Add the index below and repeat on the same questions.

```sql
CREATE INDEX chunks_cosine_idx ON chunks
USING hnsw (embedding vector_cosine_ops);
```

Inspect `EXPLAIN ANALYZE` to see which plan ran. Compare p95 latency, overlap with the exact top five and the share of questions with the right document. Check whether filtering leaves fewer than five results. Choose any distance cutoff on validation data.

For a follow-up such as “How long does it last?”, try rewriting the query with the previous turn about the locker code. Save both versions so you can catch changes in meaning.

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [pgvector and HNSW](https://github.com/pgvector/pgvector)
- [Text splitters](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter)
- [Retrieve and re-rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)
- [Reciprocal rank fusion](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

</details>

<details>
<summary><strong>Code review</strong> / The policy was retrieved. The exception wasn't.</summary>
<p></p>

A complete answer needs passages A and B. Search returns A, C and D. You have a hit and recall of 1/2, yet the answer is incomplete.

Measure the share of queries whose top three results contain **all** required passages. Compare BM25 with vector search on the same queries. Save the ranks of A and B, retrieval time and context length. Would you fetch more passages or store the exception with its rule?

</details>

---

**[Chapter 5. Tools and agents](05_tools.md)**

[Back](03_evals.md) / [All chapters](../../README.en.md#curriculum)
