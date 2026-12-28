# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import json
    from pathlib import Path

    import marimo as mo
    return (Path, json, mo)


@app.cell
def _(mo):
    mo.md(r"""
    # Что изменилось в ответах Qwen3?

    Здесь сохранены ответы двух версий ассистента. Для начала выбери «До разбора» и подвигай ползунок цены ошибки. Сколько баллов потеряла каждая версия при одинаковой точности?
    """)
    return


@app.cell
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


@app.cell
def _(Path, dataset, datasets, json):
    def read_run(name):
        path = Path(__file__).parent / name
        return json.loads(path.read_text(encoding="utf-8"))["results"]

    before, after = [read_run(name) for name in datasets[dataset.value]]
    return (after, before)


@app.cell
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


@app.cell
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


@app.cell
def _(mo):
    penalty = mo.ui.slider(1, 10, value=3, label="Цена ошибочного ответа", show_value=True)
    penalty
    return (penalty,)


@app.cell
def _(after, before, mo, penalty, summarize):
    summary = [
        {"Версия": "До", **summarize(before, penalty.value)},
        {"Версия": "После", **summarize(after, penalty.value)},
    ]
    mo.ui.table(summary, selection=None, pagination=False)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Что случилось с конкретным вопросом?

    Выбери ID из таблицы ниже. Прочерк в колонке поиска означает, что запрос до модели не дошёл. В наборе «Исходные» попробуй сравнить q06 и q18.
    """)
    return


@app.cell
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


@app.cell
def _(after, before, compare, mo):
    pairs = compare(before, after)
    _ids = [row["ID"] for row in pairs]
    _first = next((row["ID"] for row in pairs if row["Результат"] != "Оба верны"), _ids[0])
    case = mo.ui.dropdown(_ids, value=_first, label="Вопрос")
    case
    return (case, pairs)


@app.cell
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


@app.cell
def _(mo):
    show_all = mo.ui.checkbox(label="Показать и вопросы, где обе версии справились")
    show_all
    return (show_all,)


@app.cell
def _(mo, pairs, show_all):
    _rows = [
        {key: row[key] for key in ("ID", "Результат", "Вопрос", "Ожидали")}
        for row in pairs if show_all.value or row["Результат"] != "Оба верны"
    ]
    mo.ui.table(_rows, selection=None, page_size=6) if _rows else mo.md("Обе версии справились со всеми вопросами.")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Сравни «Последние» и «До разбора». При первой проверке получилось 21/24. После разбора ошибок в фильтр добавили ограничения по печати и месту доставки. Этот набор уже использовали при настройке. Сначала закрой колонку «Ожидали» и попробуй сам выбрать решение. Для спорного случая запиши, каких данных тебе не хватает. Если меняешь по нему алгоритм, отложи новые примеры для следующей проверки.

    **[Вернуться к разбору ошибок в главе 3](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/03_evals.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
