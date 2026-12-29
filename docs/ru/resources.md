# Бесплатные материалы

[Маршрут](../../README.md) / [English](../en/resources.md) / [Практикум](../../lab/README.md)

[FAQ](notebooks.md) / [Бесплатные книги](#бесплатные-книги)

Если сейчас пишешь первый API, начни с первой строки таблицы. Книги ниже удобно открывать по главам, когда в проекте появится конкретный вопрос. Примеры можно пройти без платного API.

## Что изучать по неделям

| Недели | Что открыть | Как закрепить |
| --- | --- | --- |
| 1 | [Основы Python, RU](https://education.yandex.ru/handbook/python) и [тесты FastAPI, EN](https://fastapi.tiangolo.com/tutorial/testing/) | Проверь три ответа API тестовым клиентом |
| 2-3 | [Курс по языковым моделям, RU](https://huggingface.co/learn/llm-course/ru/chapter1/1) и [Pydantic, EN](https://docs.pydantic.dev/latest/concepts/models/) | Сравни токенизацию двух формулировок и проверь JSON |
| 4 | [Руководство по оценке, EN](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Раздели примеры на разработку и итоговую проверку |
| 5-6 | [Практика RAG, EN](https://huggingface.co/learn/cookbook/en/advanced_rag) и [pgvector, EN](https://github.com/pgvector/pgvector) | Сравни точный поиск и HNSW |
| 7 | [Курс по агентам, EN](https://huggingface.co/learn/agents-course/unit0/introduction) и [MCP, EN](https://huggingface.co/learn/mcp-course/unit0/introduction) | Сделай инструмент только для чтения |
| 8 | [OWASP, EN](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Проверь доступ на двух тестовых аккаунтах |
| 9-10 | [OpenTelemetry, EN](https://opentelemetry.io/docs/concepts/signals/traces/) и [Langfuse, EN](https://langfuse.com/docs/evaluation/overview) | Найди медленный этап одного запроса |
| 11 | [LoRA, EN](https://huggingface.co/docs/peft/en/package_reference/lora) | Реши, какие ошибки можно исправить дообучением |
| 12 | [LLM Zoomcamp, EN](https://github.com/DataTalksClub/llm-zoomcamp) | Сравни свой проект с требованиями к финальной работе |

## Бесплатные книги

Если с Python пока тяжело, начни с [учебника Яндекса](https://education.yandex.ru/handbook/python) или [Think Python](https://allendowney.github.io/ThinkPython/) на английском. Когда сможешь написать функцию, которая проходит по списку словарей, возвращайся к [первому заданию](01_service.md).

Если застрял на поиске, начни с главы про RAG. Если ассистента сложно тестировать без модели, открой главу 3 Architecture Patterns with Python. Все книги ниже можно читать бесплатно на сайтах авторов или издателей.

| Задача | Книга | Что попробовать |
| --- | --- | --- |
| Поиск | [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), EN | Открой главу Information Retrieval and RAG. Замени число совпадений на TF-IDF и проверь, на каких вопросах сменился первый результат. |
| Классификация | [Natural Language Processing with Python](https://www.nltk.org/book/ch06.html), EN | В главе 6 начни с анализа ошибок. Сравни признаки двух фраз, которые классификатор отправил в разные очереди. |
| Нейросети | [Dive into Deep Learning](https://d2l.ai/), EN | Найди главу про attention. Выпиши размеры матриц запроса и ключей для одной головы. |
| Тесты без сети | [Architecture Patterns with Python](https://www.cosmicpython.com/book/chapter_03_abstractions.html), EN | В главе 3 посмотри, где отделить ввод и вывод. Подмени вызов Ollama и проверь обрыв ответа посередине JSON. |
| Отладка сервиса | [Site Reliability Engineering](https://sre.google/sre-book/monitoring-distributed-systems/), EN | Начни с четырёх сигналов. Измеряй задержку поиска и модели отдельно. Как заметишь очередь перед генерацией? |
| Собеседование | [Machine Learning Interviews Book](https://huyenchip.com/ml-interviews-book/), EN | Открой задачи по проектированию. Объясни, как проверить новую версию поиска на старых обращениях. |

## Если нет видеокарты

Начни с [поиска](../../lab/desk.py) и [классификации](../../lab/intents.py). В [блокноте](../../lab/ollama.ipynb) уже есть ответы локальной Qwen3. Сравни решения на двух версиях и проверь цену ошибки. Для новых запросов [Ollama](../../lab/README.md#замеры-ollama) тоже может работать на CPU.

[К первой главе](01_service.md) / [Отметить прогресс](../../PROGRESS.md)
