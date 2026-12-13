# Звіт до роботи
## Тема: Тестування з використанням бібліотеки pytest
### Мета роботи: Навчитись писати тести у вигляді звичайних функцій з бібліотекою pytest, використовувати параметризацію, fixtures, маркери та корисні параметри запуску

---
### Виконання роботи
* Результати виконання завдання №1;
    1. Ввів
    ```python
    pip install pytest
    pytest -v
    ```
    1. Програма вивела значення ...
    ```
    collected 16 items

    test_app.py::test_triangle_type PASSED                                   [  6%]
    test_app.py::test_allowed_figure[квадрат] PASSED                         [ 12%]
    test_app.py::test_allowed_figure[прямокутник] PASSED                     [ 18%]
    test_app.py::test_allowed_figure[трикутник] PASSED                       [ 25%]
    test_app.py::test_square_length PASSED                                   [ 31%]
    test_app.py::test_square_type PASSED                                     [ 37%]
    test_app.py::test_invalid_figure[коло] PASSED                            [ 43%]
    test_app.py::test_invalid_figure[ромб] PASSED                            [ 50%]
    test_app.py::test_invalid_figure[] PASSED                                [ 56%]
    test_app.py::test_invalid_figure[Квадрат] PASSED                         [ 62%]
    test_app.py::test_invalid_length[0] PASSED                               [ 68%]
    test_app.py::test_invalid_length[-1] PASSED                              [ 75%]
    test_app.py::test_invalid_length[-100] PASSED                            [ 81%]
    test_app.py::test_module_fixture_first PASSED                            [ 87%]
    test_app.py::test_module_fixture_second PASSED                           [ 93%]
    test_app.py::test_text_file PASSED                                       [100%]

    16 passed in 0.03s
    ```

* Результати виконання завдання №2;
    1. Добавив параметризований тест для всіх дозволених фігур
    ```python
    @pytest.mark.parametrize("figure_type", Figure.FIGURES)
    def test_allowed_figure(figure_type):
        assert Figure(figure_type, 1).type == figure_type
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_allowed_figure[квадрат] PASSED
    test_app.py::test_allowed_figure[прямокутник] PASSED
    test_app.py::test_allowed_figure[трикутник] PASSED
    ```

* Результати виконання завдання №3;
    1. Добавив fixture, яка повертає квадрат з довжиною 10 (вона залежить від іншої fixture `length`), та перевірив її властивості
    ```python
    @pytest.fixture
    def length():
        return 10

    @pytest.fixture
    def square(length):
        return Figure("квадрат", length)

    def test_square_length(square):
        assert square.get_figure_length == 10

    def test_square_type(square):
        assert square.type == "квадрат"
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_square_length PASSED
    test_app.py::test_square_type PASSED
    ```

* Результати виконання завдання №4;
    1. Добавив тести для кожного неправильного типу та кожного неправильного значення довжини
    ```python
    @pytest.mark.parametrize("figure_type", ["коло", "ромб", "", "Квадрат"])
    def test_invalid_figure(figure_type):
        with pytest.raises(AssertionError):
            Figure(figure_type, 1)

    @pytest.mark.parametrize("bad_length", [0, -1, -100])
    def test_invalid_length(bad_length):
        with pytest.raises(AssertionError):
            Figure("квадрат", bad_length)
    ```
    1. Програма вивела значення ...
    ```
    test_app.py::test_invalid_figure[коло] PASSED
    test_app.py::test_invalid_figure[ромб] PASSED
    test_app.py::test_invalid_figure[] PASSED
    test_app.py::test_invalid_figure[Квадрат] PASSED
    test_app.py::test_invalid_length[0] PASSED
    test_app.py::test_invalid_length[-1] PASSED
    test_app.py::test_invalid_length[-100] PASSED
    ```

* Результати виконання завдання №5;
    1. Добавив маркер `unit` до двох тестів та описав його у [`pyproject.toml`](./pyproject.toml)
    ```python
    [tool.pytest.ini_options]
    markers = [
        "unit: швидкі юніт-тести",
        "slow: повільні тести"
    ]
    ```
    1. Ввів
    ```python
    pytest -m unit -v
    ```
    1. Програма вивела значення ...
    ```
    collected 16 items / 14 deselected / 2 selected

    test_app.py::test_triangle_type PASSED                                   [ 50%]
    test_app.py::test_square_length PASSED                                   [100%]

    2 passed, 14 deselected in 0.01s
    ```

* Результати виконання завдання №6;
    1. Добавив у [`conftest.py`](./conftest.py) fixture зі `scope="module"` та використав її у двох тестах
    ```python
    @pytest.fixture(scope="module")
    def allowed_figures():
        print("\n[створюю allowed_figures один раз на модуль]")
        return list(Figure.FIGURES)
    ```
    ```python
    def test_module_fixture_first(allowed_figures):
        assert "квадрат" in allowed_figures

    def test_module_fixture_second(allowed_figures):
        assert len(allowed_figures) == 3
    ```
    1. Ввів
    ```python
    pytest -s -k module_fixture
    ```
    1. Програма вивела значення ...
    ```
    [створюю allowed_figures один раз на модуль]
    2 passed, 14 deselected in 0.02s
    ```
    1. Повідомлення вивелось лише один раз, отже fixture створилась один раз і використалась у двох тестах.

* Результати виконання завдання №7;
    1. Навмисно зламав тест: замінив очікувану довжину 10 на 5 та ввів
    ```python
    pytest -x --tb=short
    ```
    1. Програма вивела значення ...
    ```
    test_app.py ....F

    ______________________________ test_square_length ______________________________
    test_app.py:28: in test_square_length
        assert square.get_figure_length == 5
    E   assert 10 == 5
    FAILED test_app.py::test_square_length - assert 10 == 5
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 4 passed in 0.02s
    ```
    1. `-x` зупинив запуск одразу після першого невдалого тесту (решта 11 тестів не запускались), а `--tb=short` показав коротку інформацію: рядок 28 та що фактичне значення 10, а очікувалось 5. Після цього повернув правильне значення.

* Результати виконання завдання №8;
    1. Різниця між `unittest.TestCase` та `pytest`: у unittest тест — це метод класу, який наслідує `unittest.TestCase`, а перевірки робляться методами `self.assertEqual`, `self.assertRaises`. У pytest тест — це звичайна функція, яка починається з `test_`, а перевіряється звичайним `assert`. Підготовку даних у pytest роблять через fixtures замість `setUp`.

---
### Висновок:
- ❓ Що зроблено в роботі;
    Написано 16 тестів з pytest: параметризовані тести, fixtures (у тому числі зі scope="module" у conftest.py), маркер unit, тест з tmp_path.
- ❓ Чи досягнуто мети роботи;
    Досягнута, всі тести проходять.
- ❓ Які нові знання отримано;
    Вивчив pytest.mark.parametrize, fixtures та їх scope, conftest.py, маркери та параметри -m, -x, --tb=short.
- ❓ Чи вдалось відповісти на всі питання задані в ході роботи;
    Так.
- ❓ Чи вдалося виконати всі завдання;
    Так.
- ❓ Чи виникли складності у виконанні завдання;
    Ні.
- ❓ Чи подобається такий формат здачі роботи (Feedback);
    Формат зручний для навчання.
- ❓ Побажання для покращення (Suggestions);
    Немає.
---
