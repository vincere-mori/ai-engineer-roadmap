import argparse
import json
from urllib.error import URLError
from urllib.request import Request, urlopen

from desk import ARTICLES, retrieve, tokens

SCOPE = {
    "locker": "Expiration date or duration of validity of the locker access code or PIN. Time only.",
    "address": "Whether and when customers can change their delivery address.",
    "returns": "Where customers can find their return label. Account access only.",
    "damage": "Evidence required to report damage. Covers the need for a photo of the parcel. Nothing about deadlines, file types or image specifications.",
}

# a conservative check for details that need explicit evidence in a short policy
DETAILS = {
    "channel": {"email", "mail", "sms", "call", "phone", "chat", "notification", "text"},
    "file": {"format", "resolution", "megabytes", "mb", "jpeg", "jpg", "png", "gif", "pdf", "webp"},
    "duration": {"valid", "validity", "expires", "expire", "expiration", "minutes", "hours", "days", "weeks"},
    "actor": {"who", "whom"},
    "interface": {"url", "link", "button", "form", "menu"},
    "schedule": {"delay", "delayed", "delays", "postpone", "reschedule", "earlier", "later"},
    "print": {"color", "colour", "monochrome", "grayscale", "black", "white", "a4", "dpi"},
    "destination": {"country", "countries", "abroad", "international", "overseas", "pobox"},
}

INSTRUCTION = """Classify the customer request by the specific information requested.
If it falls within the FAQ scope, return {"status":"answered"}.
If it asks for any other detail, return {"status":"handoff"}.
The FAQ may give a conditional answer to a general question."""

SCHEMA = {
    "type": "object",
    "properties": {"status": {"enum": ["answered", "handoff"], "type": "string"}},
    "required": ["status"],
    "additionalProperties": False,
}


def generate(question, source, model):
    context = {"scope": SCOPE[source], "article": ARTICLES[source], "question": question}
    payload = {
        "model": model,
        "stream": False,
        "think": False,
        "format": SCHEMA,
        "options": {"temperature": 0, "num_predict": 160},
        "messages": [
            {"role": "system", "content": INSTRUCTION},
            {"role": "user", "content": json.dumps(context)},
        ],
    }

    request = Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=60) as response:
        result = json.load(response)

    if result.get("done_reason") == "length":
        raise ValueError("incomplete output")
    reply = json.loads(result["message"]["content"])
    if not isinstance(reply, dict) or reply.get("status") not in ("answered", "handoff"):
        raise ValueError("invalid response")
    return {"status": reply["status"]}


def missing_detail(question, article):
    query, evidence = tokens(question), tokens(article)
    for words in (query, evidence):
        if {"po", "box"} <= words:
            words.add("pobox")
    for name, terms in DETAILS.items():
        if query & terms and not evidence & terms:
            return name
    return None


def ask(question, model):
    source = retrieve(question)
    handoff = {"status": "handoff", "answer": "Please contact support.", "source": None}
    if source is None:
        return handoff

    status = generate(question, source, model)["status"]
    if status == "handoff":
        return {**handoff, "model_status": status}

    article = ARTICLES[source]
    missing = missing_detail(question, article)
    if missing:
        return {**handoff, "model_status": status, "missing": missing}

    return {"status": "answered", "answer": article, "source": source, "model_status": status}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--model", default="qwen3:1.7b")
    args = parser.parse_args()

    try:
        print(json.dumps(ask(args.question, args.model), ensure_ascii=False))
    except (URLError, OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(1, f"Local model error: {error}\n")
