# Звіт до роботи
## Тема: Загальне тестування та Unit тестування
### Мета роботи: Навчитись перевіряти дані за допомогою assert та raise, писати юніт-тести з бібліотекою unittest, використовувати subTest та mock

---
### Виконання роботи
* Результати виконання завдання №1;
    1. Добавив функцію перевірки введеного числа у [`checks.py`](./checks.py)
    ```python
    def check_number(value: str) -> int:
        if not value.strip().lstrip("-").isdigit():
            raise ValueError("Потрібно ввести ціле число")
        number = int(value)
        assert 1 <= number <= 100, "Число має бути від 1 до 100!"
        return number
    ```
    1. Програма вивела значення ...
    ```
    '42' -> 42
    '0' -> помилка: Число має бути від 1 до 100!
    'abc' -> помилка: Потрібно ввести ціле число
    ```

* Результати виконання завдання №2;
    1. Добавив функцію, яка рахує голосні літери, та тести для неї (звичайний рядок, великі літери, без голосних, порожній рядок, цифри, українські літери)
    ```python
    VOWELS = "аеєиіїоуюяaeiouy"

    def count_vowels(text: str) -> int:
        return sum(1 for ch in text.lower() if ch in VOWELS)
    ```
    ```python
    def test_count_vowels_english(self):
        self.assertEqual(2, count_vowels("hello"))

    def test_count_vowels_empty(self):
        self.assertEqual(0, count_vowels(""))

    def test_count_vowels_digits(self):
        self.assertEqual(0, count_vowels("12345"))

    def test_count_vowels_ukrainian(self):
        self.assertEqual(4, count_vowels("Україна"))
    ```
    1. Також добавив тест ділення на нуль
    ```python
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)
    ```

* Результати виконання завдання №3;
    1. Спочатку добавив тест для методу `get_angles`, якого ще не було в класі `Figure`
    ```python
    def test_angles(self):
        self.assertEqual(4, Figure("квадрат", 2).get_angles)
        self.assertEqual(4, Figure("прямокутник", 2).get_angles)
        self.assertEqual(3, Figure("трикутник", 2).get_angles)
    ```
    1. Програма вивела значення ...
    ```
    AttributeError: 'Figure' object has no attribute 'get_angles'

    Ran 1 test in 0.000s

    FAILED (errors=1)
    ```
    1. Добавив метод `get_angles` у [`app.py`](./app.py)
    ```python
    @property
    def get_angles(self) -> int:
        if self.type in ["квадрат", "прямокутник"]:
            return 4
        if self.type == "трикутник":
            return 3
        return 0
    ```
    1. Програма вивела значення ...
    ```
    test_angles (test.TestFigure.test_angles) ... ok
    ```

* Результати виконання завдання №4;
    1. Добавив тести для нульової довжини, від'ємної довжини та невідомого типу фігури, та тест з `subTest` для всіх типів `Figure`
    ```python
    def test_zero_negative_and_unknown(self):
        for figure_type, length in [("квадрат", 0), ("квадрат", -3), ("коло", 5)]:
            with self.subTest(figure_type=figure_type, length=length):
                with self.assertRaises(AssertionError):
                    Figure(figure_type, length)

    def test_all_figures_subtest(self):
        expected = {"квадрат": 4, "прямокутник": 4, "трикутник": 3}
        for figure_type in Figure.FIGURES:
            with self.subTest(figure_type=figure_type):
                figure = Figure(figure_type, 10)
                self.assertEqual(figure_type, figure.get_figure_type)
                self.assertEqual(10, figure.get_figure_length)
                self.assertEqual(expected[figure_type], figure.get_angles)
    ```
    1. `subTest` потрібен, щоб в одному тесті перевірити кілька наборів даних. Якщо один набір не пройде, буде видно, який саме (наприклад `figure_type='трикутник'`), а інші набори все одно перевіряться.

* Результати виконання завдання №5;
    1. Добавив функцію з `input()` та протестував її за допомогою `patch`
    ```python
    def ask_age() -> int:
        age = int(input("Введіть ваш вік: "))
        if age < 0:
            raise ValueError("Вік не може бути від'ємним")
        return age
    ```
    ```python
    @patch("builtins.input", return_value="25")
    def test_ask_age(self, mock_input):
        self.assertEqual(25, ask_age())
        mock_input.assert_called_once_with("Введіть ваш вік: ")
    ```
    1. `mock` підміняє `input`, тому тест не чекає, поки користувач щось введе, і завжди отримує однакове значення.

* Результати виконання завдання №6;
    1. Ввів
    ```python
    python -m unittest -v
    ```
    1. Програма вивела значення ...
    ```
    test_all_figures_subtest (test.TestFigure.test_all_figures_subtest) ... ok
    test_angles (test.TestFigure.test_angles) ... ok
    test_figure_length (test.TestFigure.test_figure_length) ... ok
    test_figure_type (test.TestFigure.test_figure_type) ... ok
    test_invalid_figure (test.TestFigure.test_invalid_figure) ... ok
    test_invalid_length (test.TestFigure.test_invalid_length) ... ok
    test_zero_negative_and_unknown (test.TestFigure.test_zero_negative_and_unknown) ... ok
    test_check_number_not_a_number (test.TestFunctions.test_check_number_not_a_number) ... ok
    test_check_number_ok (test.TestFunctions.test_check_number_ok) ... ok
    test_check_number_out_of_range (test.TestFunctions.test_check_number_out_of_range) ... ok
    test_count_symbols (test.TestFunctions.test_count_symbols) ... ok
    test_count_vowels_digits (test.TestFunctions.test_count_vowels_digits) ... ok
    test_count_vowels_empty (test.TestFunctions.test_count_vowels_empty) ... ok
    test_count_vowels_english (test.TestFunctions.test_count_vowels_english) ... ok
    test_count_vowels_no_vowels (test.TestFunctions.test_count_vowels_no_vowels) ... ok
    test_count_vowels_ukrainian (test.TestFunctions.test_count_vowels_ukrainian) ... ok
    test_count_vowels_upper_case (test.TestFunctions.test_count_vowels_upper_case) ... ok
    test_divide_by_zero (test.TestFunctions.test_divide_by_zero) ... ok
    test_ask_age (test.TestInputWithMock.test_ask_age) ... ok
    test_ask_age_negative (test.TestInputWithMock.test_ask_age_negative) ... ok

    Ran 20 tests in 0.001s

    OK
    ```

---
### Висновок:
- ❓ Що зроблено в роботі;
    Написано перевірку введеного числа, функцію підрахунку голосних, метод get_angles та 20 юніт-тестів з unittest, subTest і mock.
- ❓ Чи досягнуто мети роботи;
    Досягнута, всі тести проходять.
- ❓ Які нові знання отримано;
    Вивчив assert і raise, unittest.TestCase, setUp, assertRaises, subTest та patch з unittest.mock.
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
