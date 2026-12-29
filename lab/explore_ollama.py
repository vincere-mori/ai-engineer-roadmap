# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import json
    from pathlib import Path

    import marimo as mo
    return (Path, json, mo)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Что изменилось в ответах Qwen3?

    Сравни две версии ассистента по сохранённым ответам Qwen3. При каком штрафе за неверный ответ ты оставишь старую версию? Начни с набора «До разбора». Для примера с постаматом выбери «Исходные» и вопрос q18. Ollama не нужна.

    В режиме `marimo edit` замени `return None` своим кодом в каждом из трёх заданий. Запусти ячейку с функцией, и проверка под ней обновится сама. Можно открыть подсказку, не заглядывая в решение.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    datasets = {
        "Исходные": ("qwen3-1.7b.json", "runs/original-after.json"),
        "Дополнительные": ("runs/extra-before.json", "runs/extra-after.json"),
        "Сложные": ("runs/check-before.json", "runs/check-after.json"),
        "Последние": ("runs/unseen-before.json", "runs/unseen-after.json"),
        "До разбора": ("runs/unseen-before.json", "runs/unseen-first.json"),
    }
    dataset = mo.ui.radio(list(datasets), value="До разбора", inline=False, label="Вопросы")
    dataset
    return (dataset, datasets)


@app.cell(hide_code=True)
def _(Path, dataset, datasets, json):
    def read_run(name):
        path = Path(__file__).parent / name
        return json.loads(path.read_text(encoding="utf-8"))["results"]

    before, after = [read_run(name) for name in datasets[dataset.value]]
    return (after, before)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Сколько стоит ошибка?

    Лишняя передача оператору стоит один условный балл. Ошибочный ответ может стоить дороже. Увеличь его цену и посмотри, как изменятся суммарные потери.

    За правильное решение засчитываем нужный статус и источник. Текст читаем отдельно. Например, совпадение источника само по себе не гарантирует верную цифру.
    """)
    return


@app.cell
def _():
    def correct(row):
        if row["expected"] is None:
            return row["status"] == "handoff" and row["source"] is None
        return row["status"] == "answered" and row["source"] == row["expected"]
    return (correct,)


@app.cell(hide_code=True)
def _(correct):
    def summarize(rows, penalty):
        answered = [row for row in rows if row["status"] == "answered"]
        wrong = sum(not correct(row) for row in answered)
        hits = sum(correct(row) for row in rows)
        refusals = len(rows) - hits - wrong
        return {
            "Верно": f"{hits}/{len(rows)}",
            "Точность": f"{hits / len(rows):.1%}",
            "Лишние отказы": refusals,
            "Ошибочные ответы": wrong,
            "Потери": refusals + penalty * wrong,
        }
    return (summarize,)


@app.cell(hide_code=True)
def _(mo):
    penalty = mo.ui.slider(1, 10, value=3, label="Цена ошибочного ответа", show_value=True)
    penalty
    return (penalty,)


@app.cell(hide_code=True)
def _(after, before, mo, penalty, summarize):
    summary = [
        {"Версия": "До", **summarize(before, penalty.value)},
        {"Версия": "После", **summarize(after, penalty.value)},
    ]
    mo.ui.table(summary, selection=None, pagination=False)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 1. Цена одного решения

    Готовая функция `correct(row)` проверяет статус и источник. Используй её в `decision_cost`. Верное решение стоит 0 баллов, в том числе нужная передача оператору (`handoff`). За лишнюю передачу начисли 1, за неверный ответ (`answered`) начисли `penalty`.
    """)
    return


@app.cell
def _():
    def decision_cost(row, penalty):
        return None
    return (decision_cost,)


@app.cell(hide_code=True)
def _(after, before, decision_cost, mo, penalty, summarize):
    def check_decision_cost():
        price = penalty.value
        cases = [
            (None, "handoff", None, 0),
            ("locker", "handoff", None, 1),
            ("locker", "answered", "locker", 0),
            ("locker", "answered", "returns", 5),
            (None, "answered", "locker", 5),
        ]
        for expected, status, source, cost in cases:
            row = {"expected": expected, "status": status, "source": source}
            value = decision_cost(row, 5)
            if value is None:
                return 'Замени `return None` и запусти ячейку с функцией.'
            if value != cost:
                return f"При штрафе 5 для {row} ждали {cost}, получилось {value}."
        totals = []
        for rows in (before, after):
            total = sum(decision_cost(row, price) for row in rows)
            if total != summarize(rows, price)["Потери"]:
                return "Сумма по вопросам расходится с таблицей. Меняется ли штраф вместе с ползунком?"
            totals.append(total)
        return f"Верно. При цене ошибки {price} потери до изменений составили {totals[0]}, после {totals[1]}."

    try:
        feedback_decision_cost = check_decision_cost()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_decision_cost = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_decision_cost)
    return (feedback_decision_cost,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Начни со случая, когда в справочнике нет ответа. Если ассистент передал вопрос оператору, за что тут брать штраф?
        """),
        "Показать решение": mo.md(r"""
        ```python
        def decision_cost(row, penalty):
            if correct(row):
                return 0
            if row["status"] == "handoff":
                return 1
            return penalty
        ```

        Два одинаковых статуса `handoff` могут стоить по-разному. Поэтому сначала проверяем, верное ли решение.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Что случилось с конкретным вопросом?

    Выбери ID из таблицы ниже. Прочерк в колонке поиска означает, что запрос до модели не дошёл. В наборе «Исходные» попробуй сравнить q06 и q18.
    """)
    return


@app.cell(hide_code=True)
def _(correct):
    def compare(before, after):
        pairs = []
        for old, new in zip(before, after, strict=True):
            if any(old[k] != new[k] for k in ("id", "question", "expected")):
                raise ValueError("Для сравнения нужны одинаковые вопросы и разметка")
            outcome = {
                (True, True): "Оба верны",
                (False, True): "Исправили",
                (True, False): "Стало хуже",
                (False, False): "Оба ошиблись",
            }
            pairs.append({
                "ID": old["id"],
                "Результат": outcome[correct(old), correct(new)],
                "Вопрос": old["question"],
                "Ожидали": old["expected"] or "handoff",
                "Поиск до": old["retrieved"] or "-",
                "До": old["answer"],
                "Поиск после": new["retrieved"] or "-",
                "После": new["answer"],
                "Модель": new.get("model_status", "-"),
                "Фильтр": new.get("missing", "-"),
            })
        return pairs
    return (compare,)


@app.cell(hide_code=True)
def _(after, before, compare, mo):
    pairs = compare(before, after)
    _ids = [row["ID"] for row in pairs]
    _first = next((row["ID"] for row in pairs if row["Результат"] != "Оба верны"), _ids[0])
    case = mo.ui.dropdown(_ids, value=_first, label="Вопрос")
    case
    return (case, pairs)


@app.cell(hide_code=True)
def _(case, mo, pairs):
    _row = next(row for row in pairs if row["ID"] == case.value)
    mo.md(f"""
    **{_row["Вопрос"]}**

    {_row["Результат"]}. Ожидали `{_row["Ожидали"]}`.

    | Версия | Поиск | Ответ |
    | --- | --- | --- |
    | До | {_row["Поиск до"]} | {_row["До"]} |
    | После | {_row["Поиск после"]} | {_row["После"]} |

    Решение Qwen3 `{_row["Модель"]}`. Какой детали не хватило в статье? `{_row["Фильтр"]}`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    show_all = mo.ui.checkbox(label="Показать и вопросы, где обе версии справились")
    show_all
    return (show_all,)


@app.cell(hide_code=True)
def _(mo, pairs, show_all):
    _rows = [
        {key: row[key] for key in ("ID", "Результат", "Вопрос", "Ожидали")}
        for row in pairs if show_all.value or row["Результат"] != "Оба верны"
    ]
    mo.ui.table(_rows, selection=None, page_size=6) if _rows else mo.md("Обе версии справились со всеми вопросами.")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 2. Какие ответы стали хуже?

    Выгрузки могут прийти в разном порядке. Напиши `regression_ids` для двух списков с одинаковыми уникальными `id`. Верни список ID, где раньше решение было верным, а теперь ошибочно. Сохрани порядок первого списка. Под рукой есть `correct(row)`.
    """)
    return


@app.cell
def _():
    def regression_ids(old, new):
        return None
    return (regression_ids,)


@app.cell(hide_code=True)
def _(after, before, compare, mo, regression_ids):
    def check_regression_ids():
        good = {"expected": "locker", "status": "answered", "source": "locker"}
        bad = {"expected": "locker", "status": "handoff", "source": None}
        old = [dict(good, id="z"), dict(bad, id="b"), dict(good, id="a"), dict(bad, id="c")]
        new = [dict(bad, id="a"), dict(bad, id="z"), dict(bad, id="c"), dict(good, id="b")]
        result = regression_ids(old, new)
        if result is None:
            return 'Замени `return None` и запусти ячейку с функцией.'
        if result != ["z", "a"]:
            return "Ждали список z, a. Вопрос b исправили, c обе версии пропустили. Сверь ID и порядок."
        if regression_ids(old, old) != []:
            return "При сравнении версии с собой ждали пустой список."
        found = regression_ids(before, after[::-1])
        expected = [p["ID"] for p in compare(before, after) if p["Результат"] == "Стало хуже"]
        if found != expected:
            return "При перестановке второй выгрузки ответы разошлись с таблицей. Проверь сопоставление по id."
        if not found:
            return "Верно. На этой паре ухудшений нет. Попробуй набор «До разбора»."
        return "Верно. Найди в таблице вопросы " + ", ".join(found)

    try:
        feedback_regression_ids = check_regression_ids()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_regression_ids = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_regression_ids)
    return (feedback_regression_ids,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Представь, что второй список перевернули. Как быстро достать из него тот же вопрос? Сделай словарь с ключом `id`.
        """),
        "Показать решение": mo.md(r"""
        ```python
        def regression_ids(old, new):
            by_id = {row["id"]: row for row in new}
            return [
                row["id"] for row in old
                if correct(row) and not correct(by_id[row["id"]])
            ]
        ```

        Словарь нужен только для поиска. Порядок задаёт цикл по старой выгрузке. Если обе версии ошиблись, ухудшения нет.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 3. Какие статьи перечитать?

    Собери словарь `{статья: число ошибок}` по новой версии. Считай только неверные ответы со статусом `answered`. Группируй их по статье, которую нашёл поиск (`retrieved`). Пропусти строки без найденной статьи и все передачи оператору. Используй `correct(row)`.
    """)
    return


@app.cell
def _():
    def review_queue(rows):
        return None
    return (review_queue,)


@app.cell(hide_code=True)
def _(after, mo, review_queue, summarize):
    def check_review_queue():
        miss = {"retrieved": "locker", "source": "returns", "expected": None, "status": "answered"}
        rows = [
            miss, miss.copy(), dict(miss, retrieved="address"),
            dict(miss, retrieved=None), dict(miss, expected="returns"),
            dict(miss, status="handoff", source=None, expected="locker"),
        ]
        result = review_queue(rows)
        if result is None:
            return 'Замени `return None` и запусти ячейку с функцией.'
        if result != {"locker": 2, "address": 1}:
            return "Ждали две ошибки по locker и одну по address. Проверь поле retrieved, повторные ошибки и лишние передачи."
        if review_queue([]) != {}:
            return "Для пустого запуска ждали пустой словарь."
        queue = review_queue(after)
        for article in {row["retrieved"] for row in after} | set(queue):
            group = [row for row in after if row["retrieved"] == article]
            errors = summarize(group, 1)["Ошибочные ответы"] if article and group else 0
            if queue.get(article) != (errors or None):
                return f"Пересчитай промахи для статьи {article}."
        if not queue:
            return "Верно. Очередь пуста. В наборе «До разбора» есть ошибки для проверки."
        return f"Верно. В новой версии стоит проверить {queue}."

    try:
        feedback_review_queue = check_review_queue()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_review_queue = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_review_queue)
    return (feedback_review_queue,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        `source` указывает на статью, которую назвала модель. Она может отличаться от `retrieved`. Для первого промаха по статье пригодится `dict.get(key, 0)`.
        """),
        "Показать решение": mo.md(r"""
        ```python
        def review_queue(rows):
            counts = {}
            for row in rows:
                article = row["retrieved"]
                if article and row["status"] == "answered" and not correct(row):
                    counts[article] = counts.get(article, 0) + 1
            return counts
        ```

        Счётчик подсказывает, какие ответы перечитать. Сама статья может быть верной, даже если модель неверно поняла вопрос.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Сравни «Последние» и «До разбора». При первой проверке получилось 21/24. После разбора ошибок в фильтр добавили ограничения по печати и месту доставки. Этот набор уже использовали при настройке. Сначала закрой колонку «Ожидали» и попробуй сам выбрать решение. Для спорного случая запиши, каких данных тебе не хватает. Если меняешь по нему алгоритм, отложи новые примеры для следующей проверки.

    **[Вернуться к разбору ошибок в главе 3](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/03_evals.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
