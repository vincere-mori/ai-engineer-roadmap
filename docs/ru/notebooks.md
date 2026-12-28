# FAQ

[Все главы](../../README.md) / [English](../en/notebooks.md)

**[Посмотреть блокнот с результатами](../../lab/ollama.ipynb)** или [запустить в Google Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb).

<details>
<summary>В каком порядке проходить главы и практику?</summary>

Начни с [первой главы](01_service.md). В начале каждой главы есть ссылка на задание, в конце переход к следующей теме. Блокнот понадобится в разделе про оценку качества. Список [примеров кода](../../lab/README.md) можно открывать по мере надобности.

</details>

<details>
<summary>Что посмотреть в блокноте?</summary>

В наборе «До разбора» у обеих версий по 21 верному решению. Поменяй цену ошибки и сравни потери. Модель скачивать не нужно, в блокноте уже есть сохранённые ответы.

В Colab поменяй `dataset` или `penalty` и выполни ячейки ниже. В marimo выбери набор и передвинь ползунок. Для [новых запросов к Ollama](../../lab/README.md#как-повторить) запусти клиент на компьютере с моделью.

</details>

<details>
<summary>Как запустить без установки Python?</summary>

Открой [Google Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb). В меню «Среда выполнения» выбери «Выполнить все». Для этого примера хватит CPU. Если хочешь сохранить правки, сделай копию на Google Диске. [FAQ Colab](https://research.google.com/colaboratory/faq.html)

</details>

<details>
<summary>Почему на GitHub виден только код? Как открыть marimo?</summary>

GitHub показывает [файл marimo](../../lab/explore_ollama.py) как обычный Python-код. Для чтения с выводом ячеек открой [версию .ipynb](../../lab/ollama.ipynb). Если предпросмотр GitHub не загрузился, есть [Colab](https://colab.research.google.com/github/vincere-mori/ai-engineer-roadmap/blob/main/lab/ollama.ipynb).

Для локального запуска нужны Git и Python 3.11+. Если репозиторий уже есть, открой терминал в его корне и пропусти первые две команды.

```bash
git clone https://github.com/vincere-mori/ai-engineer-roadmap.git
cd ai-engineer-roadmap
python -m pip install marimo
marimo run lab/explore_ollama.py
```

Чтобы менять код, замени `marimo run` на `marimo edit`. [Как работает пересчёт ячеек](https://docs.marimo.io/guides/reactivity/)

</details>

<details>
<summary>Что делать, если команда marimo не найдена?</summary>

Установи библиотеки из предыдущего пункта в том же окружении, из которого запускаешь Python. Вместо `marimo run` можно вызвать `python -m marimo run lab/explore_ollama.py` из корня проекта.

Для разбора ответов нужна вся папка [lab](../../lab), включая `runs`. Если скачать только файл .py, ему неоткуда будет прочитать результаты.

</details>

**[Вернуться к заданию главы 3](03_evals.md#практика)**
