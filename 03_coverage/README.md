# Звіт до роботи
## Тема: Покриття коду (Coverage)
### Мета роботи: Навчитись вимірювати покриття коду тестами за допомогою coverage та pytest-cov, читати звіт, знаходити непокриті рядки та розгалуження, налаштовувати .coveragerc та поріг покриття

---
### Виконання роботи
* Результати виконання завдання №1;
    1. Ввів
    ```python
    pip install coverage pytest pytest-cov
    ```
    1. Добавив файл налаштувань [`.coveragerc`](./.coveragerc): `source = .` охоплює `app.py`, `branch = true` вмикає покриття розгалужень, а тестові файли виключені через `omit`, тому у звіті є лише `app.py`
    ```python
    [run]
    source = .
    branch = true

    [report]
    omit =
        test_*.py
        */tests/*
        */__init__.py
        */.venv/*
    ```

* Результати виконання завдання №2;
    1. Спочатку в `test_app.py` був тільки тест для трикутника
    ```python
    def test_triangle_angles():
        assert Figure("трикутник", 1).get_angles == 3
    ```
    1. Ввів
    ```python
    coverage erase
    coverage run -m pytest test_app.py
    coverage report -m
    ```
    1. Програма вивела значення ...
    ```
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      2      4      2    78%   13, 16
    ----------------------------------------------------
    TOTAL       14      2      4      2    78%
    ```
    1. Пропущені рядки 13 (`return 4` для квадрата і прямокутника) та 16 (`return 0` для невідомої фігури), бо тест перевіряв лише трикутник.

* Результати виконання завдання №3;
    1. Добавив тести для квадрата, прямокутника, трикутника, неправильної довжини та невідомого типу
    ```python
    @pytest.mark.parametrize(
        ("figure_type", "expected_angles"),
        [("квадрат", 4), ("прямокутник", 4), ("трикутник", 3)],
    )
    def test_get_angles(figure_type, expected_angles):
        assert Figure(figure_type, 1).get_angles == expected_angles

    def test_invalid_length():
        with pytest.raises(AssertionError):
            Figure("квадрат", 0)

    def test_unknown_type_uses_fallback():
        figure = Figure("квадрат", 1)
        figure.type = "коло"
        assert figure.get_angles == 0
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_get_angles[квадрат-4] PASSED                           [ 16%]
    test_app.py::test_get_angles[прямокутник-4] PASSED                       [ 33%]
    test_app.py::test_get_angles[трикутник-3] PASSED                         [ 50%]
    test_app.py::test_invalid_length PASSED                                  [ 66%]
    test_app.py::test_unknown_type_uses_fallback PASSED                      [ 83%]
    test_app.py::test_angles_without_assert PASSED                           [100%]
    6 passed in 0.03s

    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      0      4      0   100%
    ----------------------------------------------------
    TOTAL       14      0      4      0   100%
    ```
    1. Покриття зросло з 78% до 100%.

* Результати виконання завдання №4;
    1. Запустив окремо набір `unittest`
    ```python
    coverage erase
    coverage run -m unittest discover
    coverage report -m
    ```
    1. Програма вивела значення ...
    ```
    Ran 6 tests in 0.001s

    OK
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      0      4      0   100%
    ----------------------------------------------------
    TOTAL       14      0      4      0   100%
    ```
    1. Запустив через плагін `pytest-cov` з власним порогом 90%
    ```python
    pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90
    ```
    1. Програма вивела значення ...
    ```
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      0      4      0   100%
    ----------------------------------------------------
    TOTAL       14      0      4      0   100%
    Required test coverage of 90% reached. Total coverage: 100.00%
    12 passed in 0.03s
    ```

* Результати виконання завдання №5;
    1. Добавив у `app.py` точку входу скрипта та позначив її `pragma: no cover`
    ```python
    if __name__ == "__main__":  # pragma: no cover
        for name in Figure.FIGURES:
            print(name, Figure(name, 1).get_angles)
    ```
    1. Без `pragma: no cover` (тільки тест трикутника) програма вивела значення ...
    ```
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      17      4      8      3    64%   13, 16, 19-20
    ```
    1. З `pragma: no cover` ...
    ```
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      2      4      2    78%   13, 16
    ```
    1. Блок `if __name__ == "__main__":` виконується лише при ручному запуску файлу, а тести імпортують модуль, тому цей блок не є частиною тестованої поведінки. Його виключення не приховує важливу логіку: рядки 13 і 16 з `get_angles` все одно залишились у звіті як непокриті.

* Результати виконання завдання №6;
    1. Ввів
    ```python
    coverage html
    coverage xml
    ```
    1. HTML-звіт (`htmlcov/index.html`) призначений для людей: у браузері підсвічено, які рядки виконались, а які ні. XML-звіт (`coverage.xml`) призначений для інструментів: CI-систем та сервісів покриття (наприклад Codecov).
    ```
    <coverage version="7.18.0" lines-valid="14" lines-covered="14" line-rate="1" branches-valid="4" branches-covered="4" branch-rate="1">
    ```
    1. Добавив у Workflow `KN42 Python tests` перевірку покриття. Якщо покриття буде меншим за 90%, крок завершиться з помилкою і Workflow отримає невдалий статус
    ```python
    - name: Coverage check
      run: |
        pip install coverage pytest-cov
        cd 03_coverage
        pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90
    ```
    1. Добавив у `.gitignore` службові файли `.coverage`, `htmlcov/`, `coverage.xml` та `.pytest_cache/`.

* Результати виконання завдання №7;
    1. Добавив тест, який викликає `get_angles`, але нічого не перевіряє
    ```python
    def test_angles_without_assert():
        Figure("квадрат", 1).get_angles
    ```
    1. Запустив лише його
    ```python
    coverage run -m pytest "test_app.py::test_angles_without_assert"
    coverage report -m
    ```
    1. Програма вивела значення ...
    ```
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      14      3      4      1    67%   14-16
    ```
    1. Тест проходить і дає 67% покриття, хоча нічого не перевіряє: якщо `get_angles` поверне неправильне число, тест цього не помітить. Тест з `assert Figure(figure_type, 1).get_angles == expected_angles` гарантує саме правильний результат. Тому 100% line coverage не означає відсутності помилок, а показує тільки, що рядки виконались.
    1. Line coverage показує, чи виконався рядок хоча б раз, а branch coverage — чи пройшли тести кожен напрямок умови `if` (і коли умова істинна, і коли хибна).

---
### Висновок:
- ❓ Що зроблено в роботі;
    Виміряно покриття коду для pytest і unittest, покриття піднято з 78% до 100%, налаштовано .coveragerc, поріг 90%, pragma: no cover, HTML і XML звіти та перевірку покриття в CI.
- ❓ Чи досягнуто мети роботи;
    Досягнута.
- ❓ Які нові знання отримано;
    Вивчив coverage run/report/html/xml, pytest-cov, стовпці Stmts, Miss, Branch, BrPart, Missing, різницю між line та branch coverage.
- ❓ Чи вдалось відповісти на всі питання задані в ході роботи;
    Так.
- ❓ Чи вдалося виконати всі завдання;
    Так.
- ❓ Чи виникли складності у виконанні завдання;
    Спочатку pytest підхоплював і test_unittest.py, тому для порівняння "до" і "після" запускав окремо test_app.py.
- ❓ Чи подобається такий формат здачі роботи (Feedback);
    Формат зручний для навчання.
- ❓ Побажання для покращення (Suggestions);
    Немає.
---
