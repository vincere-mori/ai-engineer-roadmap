# 1. Основы и первый API

[Оглавление](../../README.md#маршрут) / [FAQ](notebooks.md) / [English](../en/01_service.md)

> **Задание** / [Проверить поиск по слову PIN](#запусти-поиск)

В [справочнике](../../lab/desk.py) всего четыре статьи. Начни с одной статьи и пары запросов.

## Запусти поиск

Клиент пишет `locker PIN`, а в справочнике код называется `locker code`. Найдёт ли поиск статью, если для этого нужны два разных общих слова?

Напиши `matched_words(question, article)`. Функция должна вернуть множество общих слов в нижнем регистре. Слова разделены пробелами. Синонимы пока не учитывай.

```python
question = "locker PIN"
article = (
    "the locker code "
    "expires in 48 hours"
)
```

В [Colab](https://colab.research.google.com/) или в файле `search_demo.py` добавь этот код после функции и исходных данных. Сначала прикинь, что они выведут. Потом замени `PIN` на `code` и запусти ещё раз.

```python
hits = matched_words(question, article)
print(sorted(hits))
print(len(hits) >= 2)
```

<details>
<summary><strong>Подсказка</strong></summary>
<p></p>

Что произойдёт с запросом `locker locker`, если просто считать совпадения в цикле? Попробуй `set`. Для разбиения на слова хватит `split()`.

</details>

<details>
<summary><strong>Проверить функцию на других вопросах</strong></summary>
<p></p>

Запусти после своей функции. Рядом с каждым запросом должно появиться `True`.

```python
sample = "print your return label"
cases = {
    "RETURN label": {"return", "label"},
    "label label": {"label"},
    "delivery date": set(),
}

for query, expected in cases.items():
    found = matched_words(query, sample)
    print(query, found == expected)
```

</details>

<details>
<summary><strong>Сверить вывод и посмотреть решение</strong></summary>
<p></p>

Первый запрос даёт `['locker']` и `False`. После замены получается `['code', 'locker']` и `True`. Для человека `PIN` и `code` здесь про одно и то же, но буквального совпадения нет.

```python
def matched_words(question, article):
    words = set(question.lower().split())
    return words & set(article.lower().split())
```

Оператор `&` оставляет слова, которые встретились в обоих множествах.

</details>

## Практика

[В наборе](../../lab/cases.jsonl) десять вопросов. У шести есть нужная статья, у четырёх в поле `expected` стоит `null`. Это вопросы, которые лучше передать оператору.

В полной версии поиск пропускает частые слова вроде `the` и проверяет все четыре статьи. Он возвращает лучшую, если совпадений хватает. При ничьей не выбирает ни одну.

| Минимум совпадений | Нашёл нужную статью | Вовремя отказался | Всего верно |
| --- | ---: | ---: | ---: |
| 1 слово | 6/6 | 1/4 | 7/10 |
| 2 слова | 5/6 | 4/4 | 9/10 |

Вот вопрос `q06`, который поиск пропустил. *When does my PIN expire for the locker?* Попробуй вернуть нужную статью, сохранив правильный отказ на *How do I rent a locker?* Что будет, если просто снизить порог до одного слова?

<details>
<summary><strong>Сверить ответ</strong></summary>
<p></p>

![Когда в вопросе есть locker, поиск заменяет PIN на code. Получается два совпадения. В вопросе про аренду совпадает только locker.](../../assets/pin.svg)

В обоих вопросах со статьёй совпало только слово `locker`. Даже `expire` и `expires` поиск считает разными словами. Клиент спрашивает про аренду, а мы подсовываем ему статью про код от ячейки.

В [desk.py](../../lab/desk.py) мы оставили порог в два слова. Если в вопросе есть `locker`, функция `retrieve` заменяет `pin` на `code`. Теперь поиск находит статью про код и пропускает вопрос про аренду.

</details>

<details>
<summary><strong>Повторить все десять проверок из терминала</strong></summary>
<p></p>

Нужны Git и Python 3.10 или новее. В Colab этот блок можно пропустить. Если проект уже скачан, открой папку `ai-engineer-roadmap` в терминале и выполни последние две команды.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python lab/evaluate.py
python -m unittest discover -s lab
```

Скрипт сравнивает пороги без замены синонимов. В выводе найди `correct=7/10` и `correct=9/10`. Вторая команда отдельно проверяет и `retrieve`, в том числе на банковском PIN.

</details>

<details>
<summary><strong>Если Python пока даётся тяжело</strong></summary>
<p></p>

Из [учебника по Python](https://education.yandex.ru/handbook/python) понадобятся функции, словари и множества. Открой `tokens` в [desk.py](../../lab/desk.py). Выведи слова вопроса и статьи отдельно, а потом их пересечение через `&`. Этого достаточно, чтобы вручную повторить расчёт для одного вопроса.

</details>

## Как превратить поиск в API

Для перехода к главе 2 достаточно понять, почему поиск ошибся с арендой постамата. Если собираешь сервис, ниже есть рабочий обработчик.

<details>
<summary><strong>Для своего проекта</strong> / Первый запрос к FastAPI</summary>
<p></p>

Скачай проект по командам выше. В корне `ai-engineer-roadmap`, рядом с папкой `lab`, создай файл `service.py`. Обработчик получит вопрос в формате JSON и вернёт найденную статью.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

from lab.desk import ARTICLES, retrieve

app = FastAPI()

class Question(BaseModel):
    question: str = Field(pattern=r"\S")

@app.post("/ask")
def ask(request: Question):
    source = retrieve(request.question)
    return {"source": source, "answer": ARTICLES.get(source, "Please contact support.")}
```

В терминале из той же папки запусти сервер.

```bash
python -m pip install fastapi uvicorn
python -m uvicorn service:app
```

Открой `http://127.0.0.1:8000/docs` в браузере. В разделе `POST /ask` нажми **Try it out**, вставь в поле запроса JSON ниже и нажми **Execute**.

```json
{"question": "Where is my return label?"}
```

Первые три случая в таблице можно проверить сразу. Четвёртый пригодится, когда появится отдельное хранилище.

| Что пришло | Что ожидаем |
| --- | --- |
| Вопрос про этикетку возврата | 200, текст и источник `returns` |
| Вопрос об оплате наличными | 200, `source: null` и предложение обратиться в поддержку |
| Нет поля `question` или в нём только пробелы | 422, ошибка проверки входных данных |
| Хранилище недоступно | 503 и идентификатор запроса |

Выражение `\S` требует хотя бы один непробельный символ. Для последнего теста подмени чтение статьи функцией, которая выбрасывает исключение. Если она тоже вернёт `null`, сбой базы в отчёте будет выглядеть как тысяча незнакомых вопросов.

Останови сервер через Ctrl+C. Когда захочешь продолжить, перенеси статьи в SQLite. Храни номер версии и дату публикации. Добавь к одной статье черновик и проверь через тот же API, что клиенту по-прежнему приходит опубликованный текст.

</details>

<details>
<summary><strong>Почитать по теме</strong></summary>
<p></p>

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Первый обработчик FastAPI](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html)

</details>

<details>
<summary><strong>На ревью</strong> / Как менять поиск, если у API уже есть клиенты?</summary>
<p></p>

Пусть клиент присылает `{"question": "locker PIN"}`. Договорись, как отличить пустой вопрос, отсутствие статьи и недоступный поиск. Например, возвращай 422 за пустой ввод, 200 с пустой выдачей за корректный запрос без совпадений и 503 при недоступности хранилища.

Напиши три теста через TestClient. В четвёртом добавь пробелы по краям запроса. Если поиск ничего не нашёл, проверь счётчиком, что дорогой вызов модели не состоялся.

</details>

---

**[Глава 2. Языковые модели](02_llm.md)**

[Все главы](../../README.md#маршрут)
