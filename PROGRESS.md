# Мой прогресс

[Маршрут](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.md) / [English](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/PROGRESS.en.md)

Скопируй этот файл в свой проект. Для каждого пункта хватит короткого ответа или ссылки на свой эксперимент. Если собираешь сервис, под списком есть отдельный план.

- [ ] [Поиск](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/01_service.md#запусти-поиск). Объяснить, почему два совпадения лучше одного на вопросе об аренде.
- [ ] [Языковые модели](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/02_llm.md#практика). Найти вопрос, на который статья не отвечает.
- [ ] [Оценка качества](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/03_evals.md#практика). Посчитать потери двух версий на 24 вопросах.
- [ ] [RAG](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/04_retrieval.md#практика). Восстановить пропущенное условие возврата.
- [ ] [Инструменты](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/05_tools.md#практика). Выбрать вызовы для двух диалогов.
- [ ] [Доступ](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/06_safety.md#практика). Проверить, мог ли чужой заказ попасть в контекст.
- [ ] [Мониторинг](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/07_serving.md#практика). Найти причину задержки в четыре секунды.
- [ ] [Выбор модели](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/08_optimization.md#практика). Сравнить расходы на решённое обращение.
- [ ] [Портфолио](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/09_portfolio.md#практика). Показать одно решение и вопрос, на котором оно проиграло.

<details>
<summary><strong>Для своего проекта. План разработки сервиса</strong></summary>
<p></p>

- [ ] [Основы и первый API](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/01_service.md) - Сервис с тестами и поиском без LLM
- [ ] [Языковые модели](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/02_llm.md) - Ответ по схеме и обработка отказов
- [ ] [Оценка качества](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/03_evals.md) - Набор примеров и отчёт об ошибках
- [ ] [Поиск и RAG](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/04_retrieval.md) - Ответы со ссылками на источники
- [ ] [Инструменты, агенты и MCP](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/05_tools.md) - Статус заказа и черновик обращения
- [ ] [Доступ и безопасность](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/06_safety.md) - Тесты на утечки и повторные действия
- [ ] [Запуск и мониторинг](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/07_serving.md) - Трассировка, нагрузочный тест и откат
- [ ] [Выбор модели и дообучение](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/08_optimization.md) - Сравнение качества, цены и скорости
- [ ] [Портфолио и собеседование](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/09_portfolio.md) - Демо проекта и разбор решений

</details>

## Задачи с тестами

- [ ] [Хватит ли места для исключения](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/04_retrieval.md#хватит-ли-места-для-исключения)
- [ ] [Сколько ждал клиент с учётом повторов](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/07_serving.md#сколько-ждал-клиент-с-учётом-повторов)
- [ ] [Можно ли начать пробный запуск](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/08_optimization.md#можно-ли-начать-пробный-запуск)

К каждой задаче приложи свой тест, на котором первая версия кода ошибалась.

## Журнал экспериментов

Первые две строки можно воспроизвести командой `python lab/evaluate.py`. Для своей версии запиши ещё и вопрос, на котором стало хуже.

| Версия | Что меняю | Набор | Метрика | Ошибка | Решение |
| --- | --- | --- | --- | --- | --- |
| v0 | min_hits=1 | lab | 7/10 | q07, q08, q09 | Поднять порог |
| v1 | min_hits=2 | lab | 9/10 | q06 | Проверить синонимы |

Для сервиса добавь p95 задержки, стоимость решённого запроса и условие отката. Для коротких заданий оставь ниже место под новый вопрос. Запиши, что вернули обе версии и какой ответ ты считаешь правильным.

[Как показать эти результаты на собеседовании](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/09_portfolio.md#пробное-собеседование)

## Перед выпуском

[Разобрать три новых отказа](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/review.md)

| Вопрос | Твоё решение |
| --- | --- |
| На каких данных выбрана версия и что отложено на финальную проверку? | |
| Кому стало хуже? Приведи один пример | |
| Как повторить результат из чистой копии проекта? | |
| При каком сигнале остановишь запуск и как вернёшь прошлую версию? | |
