import unittest
from unittest.mock import patch

from app import Figure
from checks import ask_age, check_number, count_symbols, count_vowels, divide


class TestFigure(unittest.TestCase):
    def setUp(self) -> None:
        self.obj = Figure("квадрат", 5)

    def test_figure_type(self):
        self.assertEqual("квадрат", self.obj.get_figure_type)

    def test_figure_length(self):
        self.assertEqual(5, self.obj.get_figure_length)

    def test_invalid_figure(self):
        with self.assertRaises(AssertionError):
            Figure("коло", 1)

    def test_invalid_length(self):
        with self.assertRaises(AssertionError):
            Figure("квадрат", 0)

    def test_angles(self):
        self.assertEqual(4, Figure("квадрат", 2).get_angles)
        self.assertEqual(4, Figure("прямокутник", 2).get_angles)
        self.assertEqual(3, Figure("трикутник", 2).get_angles)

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


class TestFunctions(unittest.TestCase):
    def test_check_number_ok(self):
        self.assertEqual(42, check_number("42"))

    def test_check_number_not_a_number(self):
        with self.assertRaises(ValueError):
            check_number("abc")

    def test_check_number_out_of_range(self):
        with self.assertRaises(AssertionError):
            check_number("0")

    def test_count_symbols(self):
        self.assertEqual(3, count_symbols("abc"))
        self.assertEqual(0, count_symbols(""))

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    def test_count_vowels_english(self):
        self.assertEqual(2, count_vowels("hello"))

    def test_count_vowels_upper_case(self):
        self.assertEqual(3, count_vowels("AEb I"))

    def test_count_vowels_no_vowels(self):
        self.assertEqual(0, count_vowels("bcd"))

    def test_count_vowels_empty(self):
        self.assertEqual(0, count_vowels(""))

    def test_count_vowels_digits(self):
        self.assertEqual(0, count_vowels("12345"))

    def test_count_vowels_ukrainian(self):
        self.assertEqual(4, count_vowels("Україна"))


class TestInputWithMock(unittest.TestCase):
    @patch("builtins.input", return_value="25")
    def test_ask_age(self, mock_input):
        self.assertEqual(25, ask_age())
        mock_input.assert_called_once_with("Введіть ваш вік: ")

    @patch("builtins.input", return_value="-1")
    def test_ask_age_negative(self, mock_input):
        with self.assertRaises(ValueError):
            ask_age()


if __name__ == "__main__":
    unittest.main(verbosity=2)
