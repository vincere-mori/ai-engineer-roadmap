# Бесплатные материалы

[Маршрут](../../README.md) / [English](../en/resources.md) / [Практикум](../../lab/README.md)

Материалы можно читать бесплатно. Для первых двух упражнений хватит CPU. Внешние API, аренда GPU и облачные сервисы в обязательную часть не входят.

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

## Если нет видеокарты

Начни с [поиска](../../lab/desk.py) и [классификации](../../lab/intents.py). Для генерации используй записанные ответы, как в [тестах](../../lab/test_ask.py). На них можно проверить формат, повторы и обработку ошибок. Качество текста оценивай отдельно на ответах настоящей модели.

[К первой главе](01_service.md) / [Отметить прогресс](../../PROGRESS.md)
