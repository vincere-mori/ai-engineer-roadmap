# FAQ

[Все главы](../../README.md#маршрут) / [English](../en/notebooks.md)

[Запуск кода](#запуск-кода) / [Как сохранить решения](#как-сохранить-решения) / [Задания с тестами](#задания-с-тестами) / [Разбор результатов](#разбор-результатов)

## С чего начать

<details>
<summary><strong>Нужно ли сначала изучать ML?</strong></summary>
<p></p>

> Для [поиска по справочнику](01_service.md) хватит функций, словарей и множеств в Python. В [главе 2](02_llm.md) понадобится понимать, как прочитать JSON. Если эти темы пока незнакомы, попробуй [задачу с заказами](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/01_foundations.md#пример-с-повторными-заказами).

</details>

<details>
<summary><strong>Что придётся писать самому?</strong></summary>
<p></p>

> В репозитории есть [поиск](../../lab/desk.py), [клиент Ollama](../../lab/ask.py) и [записанные ответы](../../lab/ollama.ipynb). На них можно пройти короткие задания по порядку.
>
> Если хочешь собрать свой сервис, начни с [обработчика запросов](01_service.md#как-превратить-поиск-в-api). В следующих главах будешь добавлять к нему новые возможности. Готового сервера с заказами в репозитории нет.

</details>

<details>
<summary><strong>Можно обойтись без GPU и ключей?</strong></summary>
<p></p>

> Первый поиск работает на обычном Python. Для сравнения ответов достаточно [открыть таблицу](03_evals.md#практика). Даже в интерактивном блокноте расчёты идут по сохранённым данным.
>
> Запускай [Ollama локально](../../lab/README.md#как-повторить), когда захочешь задать модели собственные вопросы.

</details>

<details>
<summary><strong>Уже пишу на Python. Где задачи посложнее?</strong></summary>
<p></p>

> Начни с [исключения в правилах возврата](04_retrieval.md#хватит-ли-места-для-исключения). Потом [посчитай задержку с повторами](07_serving.md#сколько-ждал-клиент-с-учётом-повторов) и [реши, стоит ли запускать новую версию](08_optimization.md#можно-ли-начать-пробный-запуск). Для собеседования [разбери три разговора](review.md#открой-три-разговора).

</details>

<details>
<summary><strong>Как за 12 недель собрать свой сервис?</strong></summary>
<p></p>

> По [плану на 12 недель](resources.md#что-изучать-по-неделям) закладывай около 6-8 часов в неделю. Начни с [одного запроса к FastAPI](01_service.md#как-превратить-поиск-в-api). В каждой главе открывай «Для своего проекта» и добавляй этот шаг к тому же сервису. В [журнале](../../PROGRESS.md) оставляй ссылку на тест или пример запроса.

</details>

## Запуск кода

<details>
<summary><strong>Как проверить свою функцию в блокноте?</strong></summary>
<p></p>

> В [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb) сначала выбери «Выполнить все». В задании замени `return None` своим кодом и нажми `Shift+Enter` дважды. Если исправил функцию, запусти заново и её, и проверку под ней.
>
> В [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama.py/wasm) дождись загрузки Python. Замени `return None` и нажми `Ctrl+Enter` в ячейке с функцией. Проверка обновится сама. Подсказку и решение можно открыть по отдельности.
>
> Локально в `marimo edit` работает то же сочетание клавиш. Если ячейки остались серыми, нажми жёлтую кнопку запуска справа внизу.

</details>

<details>
<summary><strong>Где поменять цену ошибки?</strong></summary>
<p></p>

> Открой [Google Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb), войди в аккаунт Google и выбери «Среда выполнения» >> «Выполнить все».
>
> В разделе «Сколько стоит ошибка?» поменяй `penalty` с 3 на 1 и повторно выполни эту ячейку. В наборе «До разбора» потери обеих версий должны сравняться.

</details>

<details>
<summary><strong>Как запустить marimo локально?</strong></summary>
<p></p>

> Ollama здесь не нужна. Скачай репозиторий целиком. [Блокнот marimo](../../lab/explore_ollama.py) читает JSON из папки `lab`, включая `lab/runs`. Понадобятся Git и Python 3.11 или новее.
>
> ```bash
> git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
> cd ai-engineer-roadmap
> python -m pip install marimo
> python -m marimo edit lab/explore_ollama.py
> ```
>
> Если проект уже есть, выполни последние две команды из его корня. Режим `run` подходит для просмотра без правки кода.

</details>

<details>
<summary><strong>Почему Colab не видит мою Ollama?</strong></summary>
<p></p>

> Адрес `127.0.0.1` в Colab относится к удалённой машине, где выполняется блокнот. Чтобы задать свой вопрос, открой терминал на том же компьютере, где работает Ollama, и повтори [локальный запуск](02_llm.md#ollama).

</details>

## Как сохранить решения

<details>
<summary><strong>Как в Colab продолжить с того места, где остановился?</strong></summary>
<p></p>

> В [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb) войди в Google и выбери «Файл» >> «Сохранить копию на Диске». Пиши код в копии. В следующий раз открой её с Диска. Ссылка из главы ведёт к исходному заданию.
>
> После отключения среды код останется в файле, а переменные придётся создать заново. Выбери «Среда выполнения» >> «Выполнить все».

</details>

<details>
<summary><strong>Как сохранить в molab копию со своими решениями?</strong></summary>
<p></p>

> В режиме **WebAssembly** правки пропадут при перезагрузке. Если уже начал, не закрывай вкладку с кодом. Открой [исходный блокнот](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama.py/wasm) в новой вкладке.
>
> 1. Если есть аккаунт molab, нажми **Sign In**, затем **Fork** справа вверху.
> 2. Работай в своей копии. Если часть кода уже готова, перенеси функции из первой вкладки и запусти каждую через `Ctrl+Enter`.
> 3. Добавь в закладки адрес копии. Ссылка из роудмапа снова откроет исходный блокнот.
>
> Без аккаунта можно сохранить решения на компьютере. Открой `lab/explore_ollama.py` по инструкции [локального запуска](#запуск-кода). Перенеси код в соответствующие ячейки и нажми `Ctrl+S`.

</details>

## Задания с тестами

[Задания 4-6 в Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb#scrollTo=pack_context-task) / [molab](https://molab.marimo.io/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/explore_ollama.py/wasm)

В Colab выбери «Выполнить все». В конце блокнота найдёшь `pack_context`, `request_p95`, `release`. Для `release` сначала реши задание 5.

<details>
<summary><strong>Как запустить те же задания локально?</strong></summary>
<p></p>

> Для первого запуска выполни две команды. Понадобятся Git и Python 3.11 или новее.
>
> ```bash
> git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
> cd ai-engineer-roadmap
> ```
>
> В [lab/practice.py](../../lab/practice.py) замени `raise NotImplementedError` в функции из [первого задания](04_retrieval.md#хватит-ли-места-для-исключения). Сохрани файл и запусти проверку.
>
> ```bash
> python lab/check_practice.py Context
> ```
>
> Запускай тесты из папки `ai-engineer-roadmap`. Для остальных заданий замени `Context` на `Latency` или `Release`. Без имени запустятся все три группы.

</details>

<details>
<summary><strong>Тесты прошли, хотя я ничего не написал. Почему?</strong></summary>
<p></p>

> Команда `python -m unittest discover -s lab` проверяет готовые примеры. Для своего кода запускай `python lab/check_practice.py Context`. Если видишь `NotImplementedError`, проверь имя функции в последней строке ошибки. Если видишь `AssertionError`, открой [тест](../../lab/check_practice.py) с таким же именем и сравни ожидаемый результат с тем, что вернула функция.

</details>

<details>
<summary><strong>Как понять, что пора идти дальше?</strong></summary>
<p></p>

> Измени одно условие и предскажи результат до запуска. Например, что изменится в p95, если одна и та же попытка попала в журнал дважды? Добавь свой тест и сохрани его в [журнале](../../PROGRESS.md). Если пришлось открыть решение, попробуй завтра написать функцию заново.

</details>

## Разбор результатов

<details>
<summary><strong>Статья нашлась. Почему нет ответа?</strong></summary>
<p></p>

> В [примере с постаматом](02_llm.md#практика) статья сообщает срок действия кода. Сколько раз его можно использовать, там не сказано. Поэтому помощник предлагает обратиться в поддержку.
>
> Проверь `model_status`. Если поля нет, поиск не выбрал статью. Если там `handoff`, решение приняла модель. Если модель выбрала `answered`, а у клиента всё равно `handoff`, посмотри поле `missing`. В нём указано, какой детали не нашёл фильтр.

</details>

<details>
<summary><strong>Откуда 96,9% при 21/24 в блокноте?</strong></summary>
<p></p>

> [Отчёт](../../lab/README.md#замеры-ollama) охватывает 96 вопросов после настройки. В блокноте по умолчанию открыты 24 вопроса из последней группы до разбора ошибок. На них обе версии дали по 21 верному решению.
>
> Выбери набор «Последние», чтобы увидеть результат после правок на тех же вопросах. Для независимой проверки понадобятся новые примеры.

</details>

---

[Вернуться к списку глав](../../README.md#маршрут)
