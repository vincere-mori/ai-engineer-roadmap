# ![AI Engineer Roadmap 2027](assets/cover.svg)

<div align="center">

**Русский** / [English](README.en.md) / [Главы](#маршрут) / [Книги](docs/ru/resources.md#бесплатные-книги) / [FAQ](docs/ru/notebooks.md)

</div>

«Где моя посылка?» Соберём на Python помощника, который проверяет заказы и ищет ответы в справочнике. Все девять задач можно пройти без платного API.

**[Глава 1. Поиск по слову PIN](docs/ru/01_service.md)**

## Карта

<a href="#маршрут">
  <picture>
    <source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/vincere-mori/ai-engineer-roadmap/main/assets/map-mobile.svg">
    <img width="100%" alt="Начни с глав 1-3. Подключи справочник и заказы в главах 4 и 5, проверь доступ в главе 6. Главы 7-9 посвящены запуску, расходам и портфолио." src="assets/map.svg">
  </picture>
</a>

## Маршрут

| Глава | По желанию |
| --- | --- |
| [01. Python и FastAPI](docs/ru/01_service.md) | [Первый API](docs/ru/01_service.md#как-превратить-поиск-в-api) |
| [02. Языковые модели](docs/ru/02_llm.md) | [Запуск в Ollama](docs/ru/02_llm.md#ollama) |
| [03. Оценка качества](docs/ru/03_evals.md) | [Разбор 96 вопросов](docs/ru/review.md) |
| [04. Поиск и RAG](docs/ru/04_retrieval.md) | [pgvector](docs/ru/04_retrieval.md#postgresql-и-pgvector) |
| [05. Инструменты](docs/ru/05_tools.md) | [MCP](docs/ru/05_tools.md#где-пригодится-mcp) |
| [06. Права доступа](docs/ru/06_safety.md) | [Тесты доступа](docs/ru/06_safety.md#набор-проверок) |
| [07. Мониторинг](docs/ru/07_serving.md) | [Langfuse](docs/ru/07_serving.md#поток-ответов-и-langfuse) |
| [08. Выбор модели](docs/ru/08_optimization.md) | [LoRA](docs/ru/08_optimization.md#lora) |
| [09. Портфолио](docs/ru/09_portfolio.md) | [Интервью](docs/ru/09_portfolio.md#пробное-собеседование) |

<details>
<summary><strong>Как собрать весь сервис за 12 недель</strong></summary>
<p></p>

По [плану на 12 недель](docs/ru/resources.md#что-изучать-по-неделям) на проект уйдёт примерно 6-8 часов в неделю. После каждой задачи открывай «Для своего проекта». Начни с [обработчика на FastAPI](docs/ru/01_service.md#как-превратить-поиск-в-api).

Если свой сервис уже есть, попробуй [сравнить две версии с одинаковой точностью](docs/ru/03_evals.md#практика). К собеседованию пригодятся задачи «На ревью».

</details>

## Первый эксперимент

В справочнике написано, что код от постамата действует 48 часов. А открыть ячейку дважды можно?

Сначала ответь сам, потом открой [блокнот](lab/ollama.ipynb) и сравни свой ответ с тем, что написала модель. Разбор есть в [главе 2](docs/ru/02_llm.md#практика).

<details>
<summary><strong>Что ещё попробовать?</strong></summary>
<p></p>

| Задача | Что проверить |
| --- | --- |
| [Разобрать 4500 обращений](lab/README.md#1-маршрутизация-обращений) | Когда можно выбрать одну из 150 тем автоматически, а когда лучше подсказать оператору три варианта? |
| [Повторить запуск Qwen3 в Ollama](lab/README.md#замеры-ollama) | После настройки помощник решил верно 93 задачи из 96 вместо 83. Настраивали на этих же вопросах. [Разбор ошибок](docs/ru/review.md) |
| [Подключить свой справочник](docs/ru/04_retrieval.md) | Возьми знакомые правила, например запись на курсы в вузе. Найдёт ли поиск исключение из правила? |

</details>

[Журнал экспериментов](PROGRESS.md) / [ML Engineer Roadmap](https://github.com/vincere-mori/ml-engineer-roadmap)

---

[![Звёзды](https://img.shields.io/github/stars/vincere-mori/ai-engineer-roadmap?style=social)](https://github.com/vincere-mori/ai-engineer-roadmap/stargazers) Если пригодилось, поставь звезду

[Лицензия CC BY-SA 4.0](LICENSE)
