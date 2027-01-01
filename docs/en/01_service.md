# 1. Search and a first API

[Contents](../../README.en.md#curriculum) / [FAQ](notebooks.md) / [Русский](../ru/01_service.md)

> **Exercise** / [Find a locker code using the word PIN](#run-a-search)

The delivery company's [handbook](../../lab/desk.py) has four one-sentence articles. We can read them all in a few seconds. That makes it easy to tell whether a bad answer came from the search code or from a gap in the handbook.

## Run a search

A customer types `locker PIN`. The handbook calls it a `locker code`. Will search find the article if it needs two distinct words in common?

Write `matched_words(question, article)`. Return the set of words the two strings share, in lowercase. Words are separated by spaces. Ignore synonyms for now.

```python
question = "locker PIN"
article = (
    "the locker code "
    "expires in 48 hours"
)
```

Use [Colab](https://colab.research.google.com/) or a file called `search_demo.py`. Add these lines after your function and the sample data. Predict the output, then try replacing `PIN` with `code`.

```python
hits = matched_words(question, article)
print(sorted(hits))
print(len(hits) >= 2)
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

What would a loop count for `locker locker`? Try splitting each string with `split()` and keeping the words in a `set`.

</details>

<details>
<summary><strong>Test your function on different questions</strong></summary>
<p></p>

Run this after defining your function. You should see `True` next to each query.

```python
sample = "print your return label"
cases = {
    "RETURN label": {"return", "label"},
    "label label": {"label"},
    "delivery date": set(),
}

for query, expected in cases.items():
    found = matched_words(query, sample)
    print(query, found == expected)
```

</details>

<details>
<summary><strong>Check the output and see one solution</strong></summary>
<p></p>

The first query prints `['locker']` and `False`. With `code` it prints `['code', 'locker']` and `True`. Lowercasing fixes capitalization. It can’t turn `pin` into `code`.

```python
def matched_words(question, article):
    words = set(question.lower().split())
    return words & set(article.lower().split())
```

The `&` operator keeps only the words that occur in both sets.

</details>

## A threshold that loses a good match

The full search compares all four articles. It ignores common words such as *the* and returns the highest-scoring article if there's a clear winner with enough matches. A tie means the question goes to support.

Of the [ten test questions](../../lab/cases.jsonl), six have an answer in the handbook. The other four have `expected` set to `null`.

| Minimum matches | Right article | Correct handoff | Total |
| --- | ---: | ---: | ---: |
| One word | 6/6 | 1/4 | 7/10 |
| Two words | 5/6 | 4/4 | 9/10 |

The missed question, `q06`, asks “When does my PIN expire for the locker?” Try to retrieve the article while still handing off “How do I rent a locker?” What happens if you simply lower the threshold to one word?

<details>
<summary><strong>Check your prediction</strong></summary>
<p></p>

![With locker in the question, PIN maps to code. The first question now has two matches. The rental question only matches locker.](../../assets/pin.en.svg)

Even *expire* and *expires* count as different words here. At a threshold of one, the shared word *locker* is enough to retrieve the article about the code. It says nothing about rentals.

In [desk.py](../../lab/desk.py), `retrieve` keeps the two-word threshold and treats *PIN* as *code* when the question also mentions a locker. Try a bank PIN as a counterexample.

</details>

<details>
<summary><strong>Run all ten questions from a terminal</strong></summary>
<p></p>

Use Git and Python 3.10 or newer. If you have the repository already, run the last two commands from its root.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python lab/evaluate.py
python -m unittest discover -s lab
```

The evaluation compares the thresholds without synonyms. Look for `correct=7/10` and `correct=9/10`. The tests also check the synonym rule and the bank PIN case.

</details>

## Build

If you can explain why the rental question went wrong, you're ready for chapter 2. For a working API, expand the project below.

<details>
<summary><strong>Your project</strong> / Serve the search function with FastAPI</summary>
<p></p>

Use the clone instructions above. Create `service.py` in the project root, next to the `lab` directory. The endpoint accepts a JSON question and returns a source and an answer.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

from lab.desk import ARTICLES, retrieve

app = FastAPI()

class Question(BaseModel):
    question: str = Field(pattern=r"\S")

@app.post("/ask")
def ask(request: Question):
    source = retrieve(request.question)
    return {"source": source, "answer": ARTICLES.get(source, "Please contact support.")}
```

Run the server from the same folder.

```bash
python -m pip install fastapi uvicorn
python -m uvicorn service:app
```

Open `http://127.0.0.1:8000/docs`. Expand `POST /ask`, click **Try it out**, paste this request and click **Execute**.

```json
{"question": "Where is my return label?"}
```

| Input | Expected response |
| --- | --- |
| The request above | 200, source `returns` and the article text |
| “Do you accept cash?” | 200, `source: null` and a handoff |
| A missing question or only spaces | 422, input validation error |
| Article storage unavailable | 503 with a request ID once you add storage |

The first three cases work with this example. The pattern `\S` requires a non-whitespace character. Stop the server with Ctrl+C.

For the fourth case, move article text into SQLite and simulate an unavailable database. If the app treats a read failure like a missing article, a database outage will look like a sudden rush of unfamiliar questions.

[Your first FastAPI endpoint](https://fastapi.tiangolo.com/tutorial/first-steps/) / [Testing](https://fastapi.tiangolo.com/tutorial/testing/)

</details>

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html)

</details>

<details>
<summary><strong>Code review</strong> / Can you change search without breaking API clients?</summary>
<p></p>

A client sends `{"question": "locker PIN"}`. Agree on three separate responses. For example, return 422 for blank input, 200 with an empty result for a valid query without matches and 503 when the store is unavailable.

Cover all three with TestClient. In a fourth test, pad the query with spaces. Count model calls and verify that a search with no results makes none.

</details>

---

**[Chapter 2. Working with a language model](02_llm.md)**

[All chapters](../../README.en.md#curriculum)
