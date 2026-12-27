import json
from collections import Counter
from urllib.request import urlopen

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, f1_score, top_k_accuracy_score
from sklearn.pipeline import FeatureUnion
from sklearn.svm import LinearSVC

REVISION = "828f8093932c8fe6ca7936c3d2e52903b1c523de"
URL = f"https://raw.githubusercontent.com/clinc/oos-eval/{REVISION}/data/data_full.json"


def normalize(text):
    return " ".join(text.lower().split())


with urlopen(URL, timeout=45) as response:
    data = json.load(response)

test_text, test_labels = zip(*data["test"])
test_keys = {normalize(text) for text in test_text}
train = [(text, label) for text, label in data["train"] if normalize(text) not in test_keys]
train_text, train_labels = zip(*train)
print(f"train={len(train)}  test={len(test_text)}  classes={len(set(train_labels))}")

words = TfidfVectorizer(sublinear_tf=True)
combined = FeatureUnion([
    ("words", TfidfVectorizer(sublinear_tf=True, ngram_range=(1, 2))),
    ("chars", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2, sublinear_tf=True)),
])

for name, vectorizer in [("Words", words), ("Words + characters", combined)]:
    x_train = vectorizer.fit_transform(train_text)
    x_test = vectorizer.transform(test_text)
    model = LinearSVC(dual=True, random_state=127).fit(x_train, train_labels)
    scores = model.decision_function(x_test)
    pred = model.classes_[scores.argmax(axis=1)]

    accuracy = accuracy_score(test_labels, pred)
    top3 = top_k_accuracy_score(test_labels, scores, k=3, labels=model.classes_)
    f1 = f1_score(test_labels, pred, average="macro")
    print(f"{name}: {np.sum(pred == test_labels)}/{len(pred)}  top-1={accuracy:.2%}  top-3={top3:.2%}  macro-F1={f1:.4f}")
    print("Most frequent confusion:")
    errors = [(a, str(b)) for a, b in zip(test_labels, pred) if a != b]
    print(Counter(errors).most_common(1))
