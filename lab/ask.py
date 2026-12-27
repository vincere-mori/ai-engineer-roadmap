import argparse
import json
from urllib.error import URLError
from urllib.request import Request, urlopen

from desk import ARTICLES, search

SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"enum": ["answered", "handoff"], "type": "string"},
        "answer": {"type": "string"},
    },
    "required": ["status", "answer"],
    "additionalProperties": False,
}


def generate(question, article, model):
    payload = {
        "model": model,
        "stream": False,
        "think": False,
        "format": SCHEMA,
        "options": {"temperature": 0, "num_predict": 160},
        "messages": [
            {"role": "system", "content": "Answer using only the supplied article. If it does not answer the question, choose handoff with an empty answer. Return JSON with status and answer."},
            {"role": "user", "content": json.dumps({"question": question, "article": article})},
        ],
    }

    request = Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=60) as response:
        result = json.load(response)

    if result.get("done_reason") == "length":
        raise ValueError("incomplete output")
    return json.loads(result["message"]["content"])


def ask(question, model):
    source = search(question, min_hits=2)
    handoff = {"status": "handoff", "answer": "Please contact support.", "source": None}
    if source is None:
        return handoff

    reply = generate(question, ARTICLES[source], model)
    if not isinstance(reply, dict) or not isinstance(reply.get("answer"), str):
        raise ValueError("invalid response")
    if reply.get("status") == "handoff":
        return handoff
    if reply.get("status") != "answered" or not reply["answer"].strip():
        raise ValueError("invalid response")

    return {"status": "answered", "answer": reply["answer"].strip(), "source": source}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--model", default="qwen3:1.7b")
    args = parser.parse_args()

    try:
        print(json.dumps(ask(args.question, args.model), ensure_ascii=False))
    except (URLError, OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"Local model error: {error}\n")
