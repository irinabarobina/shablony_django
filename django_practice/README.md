# Лекции 4.1 и 4.2 — Шаблоны Django

Решения семи заданий: лекция 4.1 (слайды 22, 37, 39–41), лекция 4.2 (слайды 6 и 9).

| Задание | Файлы / адрес |
| --- | --- |
| Задача № 2 — проект library, приложение catalog | manage.py, library/, catalog/ |
| Задача № 3 — сведения о книге | catalog/views.py, templates/catalog/book_detail.html, / |
| Практика № 1 — PokéAPI | pokemon_api.py |
| Практика № 2 — Dog API + Django | catalog/dog_api.py, catalog/views.py, templates/catalog/dogs.html, /dogs/ |
| Практика № 3 — команда Pokémon | pokemon_team.py (использует pokemon_api.py) |
| Задача № 4 — CSS и фильтр цены | static/css/style.css, catalog/templatetags/custom_filters.py, / |
| Задача № 5 — наследование и список книг | templates/base.html, templates/catalog/book_list.html, /books/ |

## Запуск в PyCharm

Нужен Python 3.10+ (рекомендуется 3.12 или 3.13). Распакуйте ZIP, откройте папку django_practice через File → Open, выберите интерпретатор Python и виртуальное окружение. В терминале из папки с manage.py:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ (книга), http://127.0.0.1:8000/books/ (список книг) и http://127.0.0.1:8000/dogs/ (породы). Введите `african, chow, dingo` и нажмите «Показать фотографии». Остановка сервера: Ctrl+C.

В списке книг нажмите «Подробнее» для перехода к отдельной книге. Цены учебные, выводятся через собственный фильтр `format_currency`. Шаблоны наследуют `base.html`, который подключает меню, подвал и CSS.

## Консольные программы

В другом терминале либо после остановки сервера:

```bash
python pokemon_api.py
python pokemon_team.py
```

В первой программе введите `clefairy`. Во второй добавьте `pikachu` и `bulbasaur` через пункт 1, затем выберите пункты 3, 4, 5 для просмотра, поиска и боя, пункт 2 для удаления. Команда хранится в памяти до завершения программы. Бой учебный: первым ходит более быстрый покемон, урон зависит от атаки и защиты, победитель определяется при исчерпании HP противника; исходные характеристики не меняются. Правила выбраны для демонстрации, а не для точного воспроизведения игры.

## Проверки

```bash
python -m unittest test_api -v
python manage.py check
python manage.py test catalog
```

Тесты подменяют HTTP-ответы и не требуют сети. Для обычной работы PokéAPI и Dog API необходим интернет. Сведения о книге — демонстрационный словарь, как в примере с контекстом из лекции; отдельная модель БД для книги не требовалась. Список собак включает породы и подпороды (`hound/afghan`). За раз разрешено до 10 пород, чтобы не перегружать внешний API.

Документация: https://pokeapi.co/docs/v2 и https://dog.ceo/dog-api/documentation/.

## GitHub

Загрузите папку проекта с исходными файлами, не включая .venv, .idea, __pycache__, db.sqlite3 и .env. В архиве эти файлы отсутствуют. Настройки DEBUG и демонстрационный SECRET_KEY предназначены исключительно для локальной учебной работы.
