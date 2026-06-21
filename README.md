# Diplom_1 — юнит-тесты Stellar Burgers

# О чём проект
Юнит-тесты для учебной программы, которая помогает собрать бургер в [Stellar Burgers](https://stellarburgers.education-services.ru/).
Проверяю классы `Bun`, `Burger`, `Ingredient` и `Database` из пакета `praktikum`.

# Что проверяют тесты
- `Bun` — получение названия булочки
- `Burger` — установка булки, добавление ингредиента, расчёт цены, формирование чека
- `Ingredient` — цена и тип (соус или начинка)
- `Database` — списки доступных булок и ингредиентов, количество ингредиентов по типу

Тесты лежат в `tests/` (`test_bun.py`, `test_burger.py`, `test_ingredient.py`, `test_database.py`).

# Как запустить
1. Создать venv и установить зависимости (если папка `venv` уже есть — создание можно пропустить, достаточно активировать):
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Запустить все тесты:
   `pytest -v`

3. Запустить один файл, например:
   `pytest tests/test_burger.py -v`

4. Отчёт о покрытии (опционально):
   `pytest --cov=praktikum --cov-report=html`
   HTML-отчёт появится в `htmlcov/index.html` (покрытие ~94%).

# Структура проекта
- `praktikum/` — код программы (`bun.py`, `burger.py`, `ingredient.py`, `database.py`, `ingredient_types.py`)
- `tests/` — юнит-тесты по классам
- `requirements.txt`

# Какие технологии использовал
- Python 3.12
- pytest
- pytest-cov
- unittest.mock (моки в тестах `Burger`)
