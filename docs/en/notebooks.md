# Debugging assistant decisions

[Curriculum](../../README.en.md) / [Lab](../../lab/README.en.md#ollama-results) / [Books](resources.md#free-books) / [Русский](../ru/notebooks.md)

Start with `q18`. Both versions saw the same policy. Why did the first assume the code was single-use? Compare it with `q06`, which never reached the original model.

## Choose a runtime

[Open in Google Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb) / [marimo source](../../lab/explore_ollama.py) / [Jupyter file](../../lab/ollama.ipynb)

The exercises are in Russian. For the browser version, save a copy in Drive, keep the CPU runtime and select Runtime >> Run all. The notebook downloads only JSON from GitHub. No model is required.

For local use, create a Python 3.11+ environment and run these commands from the repository root.

```bash
python -m pip install marimo
marimo edit lab/explore_ollama.py
```

[marimo](https://docs.marimo.io/guides/reactivity/) keeps notebooks in a Python file. Change the error cost and dependent cells rerun automatically. Use `marimo run lab/explore_ollama.py` to show only the interface. Inspect the code changes in Git.

Before sharing, restart the runtime and run every cell in order. Files in `/content` disappear when the VM is deleted. Save results to Drive or download them. Free GPU availability and [Colab limits](https://research.google.com/colaboratory/faq.html) vary.

## Reviewing the next change

1. Keep the old responses and knowledge base version. Match by ID and text. If the labels change, rescore the baseline first.
2. Reproduce one failure with the correct article supplied manually. If that fixes the answer, inspect retrieval. Otherwise check whether the article contains the requested fact.
3. Write a counterexample before editing. Try a bank PIN alongside the locker PIN or ask to extend a code instead of asking when it expires.
4. Check both fixes and regressions. In the notebook, raise the penalty for unsupported answers relative to unnecessary handoffs. These are illustrative points. Ask support about actual costs before using them in production.
5. Compare latency on similar requests. A few extra early rejections can improve the overall median while inference gets slower.

## Running a live model

The notebooks read recorded runs. Inside a hosted Colab runtime, `127.0.0.1` points to that runtime. Run the [client and evaluation](../../lab/README.en.md#reproduce) on the computer hosting Ollama.

Keep a small set of anonymized cases in Git. Put network calls in a separate Python module. Moving a slider should never resend the entire dataset to a paid API.
