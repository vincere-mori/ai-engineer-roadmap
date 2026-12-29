# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    from collections import Counter
    from math import ceil

    import json
    from pathlib import Path

    import marimo as mo
    return (Counter, ceil, Path, json, mo)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Что изменилось в ответах Qwen3?

    Сравни две версии ассистента по сохранённым ответам Qwen3. При каком штрафе за неверный ответ ты оставишь старую версию? Начни с набора «До разбора». Для примера с постаматом выбери «Исходные» и вопрос q18. Ollama не нужна.

    В заданиях 4-6 соберёшь контекст для модели, посчитаешь задержку и решишь, стоит ли запускать новую версию.

    В molab или `marimo edit` замени `return None` своим кодом и нажми `Ctrl+Enter`. Проверка под функцией обновится сама. Подсказка и решение открываются отдельно.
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
    return (after, before, read_run)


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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Пилот для службы поддержки

    Задание 4 можно решать отдельно. Для шестого понадобится функция из пятого.
    """)
    return


@app.cell(hide_code=True)
def _():
    def run_check(test):
        try:
            message = test()
        except OSError as error:
            return f"Не удалось прочитать прогоны. Проверь соединение и повтори проверку. {error}"
        except (TypeError, ValueError, IndexError, KeyError, AttributeError, NameError, ZeroDivisionError, NotImplementedError) as error:
            return f"Проверь аргументы и тип результата. {type(error).__name__}: {error}"
        return message if message is not None else "Замени `return None` и запусти ячейку с функцией."
    return (run_check,)


@app.cell(hide_code=True)
def _(Counter, correct, datasets, read_run):
    def outcome(row):
        if row["status"] not in ("answered", "handoff"):
            raise ValueError(f"Unknown status for {row['id']}")
        if row["status"] == "handoff" and row["source"] is not None:
            raise ValueError(f"Unexpected source for {row['id']}")
        if correct(row):
            return "correct"
        return "miss" if row["status"] == "handoff" else "wrong"


    def index_by_id(rows):
        index = {row["id"]: row for row in rows}
        if len(index) != len(rows):
            raise ValueError("Duplicate question ID")
        return index


    def review(before, after):
        old, new = index_by_id(before), index_by_id(after)
        if not old or old.keys() != new.keys():
            raise ValueError("Expected the same nonempty set of IDs")
        changes = Counter()
        regressions = []
        for key, row in old.items():
            candidate = new[key]
            if any(row[field] != candidate[field] for field in ("question", "expected")):
                raise ValueError(f"Changed example: {key}")
            a, b = outcome(row), outcome(candidate)
            changes[a, b] += 1
            if a == "correct" and b != "correct":
                regressions.append(key)
        return changes, regressions


    def load_runs():
        old, new = [], []
        for original, revised in datasets.values():
            if revised.endswith("-after.json"):
                old.extend(read_run(original))
                new.extend(read_run(revised))
        return old, new
    return (load_runs, outcome, review)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 4. Поместится ли исключение?

    У модели осталось 80 токенов. Правило возврата занимает 60, исключение про наушники ещё 30. Ниже в выдаче есть независимый фрагмент на 20 токенов. Что получит модель?

    Иди по ID из `ranked` в порядке выдачи. В словаре `chunks` каждому ID соответствует пара `(число токенов, ID обязательного продолжения)`. Значение `None` завершает цепочку.

    Бери цепочку целиком. Если фрагмента нет или места не хватает, пропусти кандидата и попробуй следующего. Верни список ID в порядке добавления. Общий фрагмент оплачивается один раз. При цикле остановись перед повторным ID.

    [Глава 4](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/04_retrieval.md#хватит-ли-места-для-исключения)
    """)
    return


@app.cell
def _():
    def pack_context(ranked, chunks, budget):
        return None
    return (pack_context,)


@app.cell(hide_code=True)
def _(mo, pack_context, run_check):
    def check_pack_context():
        chunks = {"A": (60, "B"), "B": (30, None), "C": (20, None)}
        result = pack_context(["A", "C"], chunks, 80)
        if result is None:
            return None
        if result != ["C"]:
            return f"Без B правило A неполно. При бюджете 80 ждали только C, получили {result}."
        if pack_context(["A", "C"], chunks, 90) != ["A", "B"]:
            return "На A и B хватает ровно 90 токенов. Проверь границу бюджета."
        shared = {"A": (50, "B"), "B": (20, None), "C": (10, "B")}
        if pack_context(["A", "A", "C", "B"], shared, 80) != ["A", "B", "C"]:
            return "A и C ссылаются на B. Сколько раз ты вычел его стоимость?"
        missing = {"A": (10, "B"), "B": (10, "gone"), "C": (20, None)}
        if pack_context(["missing", "A", "C"], missing, 20) != ["C"]:
            return "В конце цепочки нет фрагмента. Все 20 токенов должны остаться для C."
        class Cycle(dict):
            reads = 0

            def __getitem__(self, key):
                self.reads += 1
                if self.reads > 100:
                    raise ValueError("Цепочка зациклилась. Остановись на повторном ID.")
                return super().__getitem__(key)

            def get(self, key, default=None):
                return self[key] if key in self else default

        cycle = Cycle({"A": (3, "B"), "B": (2, "C"), "C": (4, "B")})
        if pack_context(["A", "B"], cycle, 9) != ["A", "B", "C"]:
            return "Цепочка A, B, C снова приводит к B. Остановись перед вторым B."
        if pack_context(["A", "B"], cycle, 6) != ["B", "C"]:
            return "A не вошёл. Начни обход заново с B. На B и C места хватает."
        return "Верно. Правило попадает в контекст вместе с исключением, даже если на него ссылаются дважды."

    feedback_pack_context = run_check(check_pack_context)
    mo.md(feedback_pack_context)
    return (feedback_pack_context,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Собери цепочку во временный список. Храни посещённые ID и прекращай обход на повторе, иначе код может зациклиться. Когда можно вычесть токены из общего бюджета?
        """),
        "Показать решение": mo.md(r"""
        ```python
        def pack_context(ranked, chunks, budget):
            result = []
            used = set()
            for start in ranked:
                group = []
                visited = set()
                cost = 0
                key = start
                while key is not None and key not in used and key not in visited:
                    if key not in chunks:
                        break
                    visited.add(key)
                    group.append(key)
                    size, key = chunks[key]
                    cost += size
                else:
                    if cost <= budget:
                        result.extend(group)
                        used.update(group)
                        budget -= cost
            return result
        ```

        При 80 токенах поместится только третий фрагмент. При 90 войдут правило и исключение. Но если третий фрагмент сообщает лишь часы работы, можно ли отвечать про возврат? Проверь отдельно, что помощник сделает с таким контекстом.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 5. Сколько ждал клиент?

    Первая попытка заняла 50 мс, вторая ещё 80. В журнал первая попала дважды. Что увидит команда на графике p95?

    `attempts` бывает списком или генератором троек `(ID обращения, номер попытки, мс)` в любом порядке. Попытки идут одна за другой. Время между ними уже включено в следующую попытку.

    Считай одинаковые записи один раз. Вызови `ValueError`, если журнал пуст, номера идут с пропусками или не с единицы, либо у одной попытки указано разное время.

    Сложи время по каждому обращению и верни p95. В отсортированном ряду из `n` обращений это позиция `ceil(0.95 * n)` при счёте с единицы. Функция `ceil` уже есть в блокноте.

    [Глава 7](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/07_serving.md#сколько-ждал-клиент-с-учётом-повторов)
    """)
    return


@app.cell
def _():
    def request_p95(attempts):
        return None
    return (request_p95,)


@app.cell(hide_code=True)
def _(mo, request_p95, run_check):
    def check_request_p95():
        attempts = [("a", 2, 80), ("b", 1, 110), ("a", 1, 50), ("a", 1, 50)]
        result = request_p95(attempts)
        if result is None:
            return None
        if result != 130:
            return f"У запроса a две попытки по 50 и 80 мс. Строка с 50 мс повторилась. Ждали 130, получили {result}."
        rows = [(i, 1, i) for i in range(1, 21)]
        if request_p95(rows) != 19 or request_p95(iter(rows)) != 19:
            return "Для 20 запросов нужна 19-я позиция. Проверь и список, и одноразовый генератор."
        if request_p95(rows + [(2, 2, 80)]) != 20:
            return "Повторная попытка изменила время запроса 2. Запросов по-прежнему 20."
        if request_p95(rows + [(21, 1, 81)]) != 20:
            return "Теперь запросов 21. Округли номер позиции вверх."
        for broken in ([], [("a", 2, 5)], [("a", 1, 2), ("a", 3, 1)],
                       [("a", 1, 3), ("a", 1, 4)], [("a", 0, 8)]):
            try:
                request_p95(broken)
            except ValueError:
                continue
            return f"Для {broken} ждали ValueError. Проверь нумерацию и конфликтующие времена."
        return "Верно. Дубли не влияют на p95, а время повторной попытки входит в ожидание клиента."

    feedback_request_p95 = run_check(check_request_p95)
    mo.md(feedback_request_p95)
    return (feedback_request_p95,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Сгруппируй данные сначала по ID обращения, затем по номеру попытки. Двадцать обращений и двадцать одна строка в журнале могут запросто дать разные позиции p95.
        """),
        "Показать решение": mo.md(r"""
        ```python
        def request_p95(attempts):
            requests = {}
            for key, number, ms in attempts:
                parts = requests.setdefault(key, {})
                if number in parts and parts[number] != ms:
                    raise ValueError((key, number))
                parts[number] = ms

            if not requests:
                raise ValueError("No requests")

            times = []
            for key, parts in requests.items():
                if min(parts) != 1 or max(parts) != len(parts):
                    raise ValueError(key)
                times.append(sum(parts.values()))
            times.sort()
            return times[ceil(0.95 * len(times)) - 1]
        ```

        Клиент ждал 130 мс. Добавь к тесту медленную попытку для одного из двадцати обращений. Почему максимум мог вырасти на секунду, а p95 всего на миллисекунду?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 6. Можно запускать пилот?

    Поддержка согласна на пилот, если суммарные потери снизились и ни по одной теме не выросли. Команда сервиса проверяет p95. Пройдёт ли версия при лимите 2500 мс? А при 2400?

    `load_runs()` даёт два списка ответов на все 96 вопросов. Выбор набора и штрафа в начале блокнота здесь ни на что не влияет.

    1. Вызови `review(before, after)`. Функция сверяет вопросы и разметку по ID, возвращает счётчики переходов и список новых ошибок. Для несовместимых пар оставь `ValueError`.
    2. Получи категорию ответа через `outcome(row)`. За `correct` начисли 0 баллов, за `miss` один, за `wrong` три. Группируй по `expected`, включая `None` как отдельную тему.
    3. Для новой версии посчитай задержку через свой `request_p95`. Каждая запись содержит `id` и полное время `ms` одной попытки. Ровно `limit_ms` допустимо.

    Верни `(потери до, потери после, p95, отсортированный список ID новых ошибок, разрешить пилот)`. Последнее поле равно `True`, только если пройдены все проверки.

    [Глава 8](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/08_optimization.md#можно-ли-начать-пробный-запуск)
    """)
    return


@app.cell
def _():
    def release(before, after, limit_ms):
        return None
    return (release,)


@app.cell(hide_code=True)
def _(load_runs, mo, release, request_p95, run_check):
    def check_release():
        if request_p95([("x", 1, 30)]) is None:
            return "Сначала допиши request_p95 в задании 5."
        row = {"id": "x", "expected": None, "question": "?", "ms": 30,
               "status": "handoff", "source": None}
        wrong = dict(row, status="answered", source="locker")
        result = release([wrong], [row], 30)
        if result is None:
            return None
        if result != (3, 0, 30, [], True):
            return f"Тема None. Ошибка сменилась верной передачей оператору, p95 ровно на границе. Получилось {result}."
        if release([row], [row], 30)[-1]:
            return "Потери остались прежними. Для пилота они должны снизиться."
        old, new = load_runs()
        result = release(old, new[::-1], 2500)
        expected = (19, 3, 2487.56, ["c02", "c08", "u04"], True)
        if result != expected:
            return f"На 96 вопросах ждали {expected}, получили {result}. Сопоставь ответы по ID и проверь веса 0, 1 и 3."
        if release(old, new, 2400) != (*expected[:-1], False):
            return "При лимите 2400 мс должно измениться только решение о запуске."
        for broken in (new[:-1], new + new[:1], [dict(new[0], expected=None)] + new[1:],
                       [dict(new[0], question="changed")] + new[1:]):
            try:
                release(old, broken, 2500)
            except ValueError:
                continue
            return "В паре пропал или повторился ID, изменилась разметка или текст. Вызови review до расчёта потерь."
        locker = next(r for r in new if r["expected"] == "locker" and r["status"] == "answered")
        locker.update(status="handoff", source=None)
        if release(old, new, 2500)[-1]:
            return "Общие потери упали, но тема locker стала хуже. Сравни потери отдельно по каждому expected."
        return "Верно. На 96 вопросах потери упали с 19 до 3. При p95 2487,56 мс пилот проходит лимит 2500 мс и не проходит 2400 мс."

    feedback_release = run_check(check_release)
    mo.md(feedback_release)
    return (feedback_release,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Проверь случай, в котором помощник исправил десять ошибок с адресами, но хуже отвечает про постаматы. Что покажут общая сумма и разбивка по темам?
        """),
        "Показать решение": mo.md(r"""
        ```python
        def release(before, after, limit_ms):
            _, regressions = review(before, after)
            costs = {"correct": 0, "miss": 1, "wrong": 3}

            def losses(rows):
                totals = {}
                for row in rows:
                    topic = row["expected"]
                    totals[topic] = totals.get(topic, 0) + costs[outcome(row)]
                return totals

            old, new = losses(before), losses(after)
            previous, current = sum(old.values()), sum(new.values())
            p95 = request_p95((row["id"], 1, row["ms"]) for row in after)
            ok = (
                current < previous
                and p95 <= limit_ms
                and all(new[topic] <= cost for topic, cost in old.items())
            )
            return previous, current, p95, sorted(regressions), ok
        ```

        Для проверки вручную вызови `release(*load_runs(), 2500)`. Почему новые ошибки на `c02`, `c08` и `u04` не остановили пилот? Эти вопросы уже использовали при настройке.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **[Посмотреть, что именно пошло не так в трёх ответах](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/docs/ru/review.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
