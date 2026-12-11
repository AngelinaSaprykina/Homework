import unittest

from lark.exceptions import VisitError
from src.translator import translate

class TestTranslator(unittest.TestCase):
    """Проверяет преобразование значений."""

    def test_number(self):
        """Проверяет преобразование числа."""
        self.assertEqual(translate("10.5"), 10.5)

    def test_string(self):
        """Проверяет преобразование строки."""
        self.assertEqual(translate("'hello'"), "hello")

    def test_array(self):
        """Проверяет преобразование массива."""
        self.assertEqual(translate("(10.0, 20.0)"), [10.0, 20.0])

    def test_empty_array(self):
        """Проверяет пустой массив."""
        self.assertEqual(translate("()"), [])

    def test_nested_array(self):
        """Проверяет вложенный массив."""
        result = translate("(10.0, (20.0, 'hello'))")
        self.assertEqual(result, [10.0, [20.0, "hello"]])

    def test_single_comment(self):
        """Проверяет удаление однострочного комментария."""
        self.assertEqual(translate("# comment\n10.0"), 10.0)

    def test_multiline_comment(self):
        """Проверяет удаление многострочного комментария."""
        self.assertEqual(translate("--[[\ncomment\n]]\n10.0"), 10.0)

    def test_add(self):
        """Проверяет сложение."""
        self.assertEqual(translate("@{+ 10.0 20.0}"), 30.0)

    def test_sort(self):
        """Проверяет сортировку."""
        result = translate("@{sort (30.0, 10.0, 20.0)}")
        self.assertEqual(result, [10.0, 20.0, 30.0])

    def test_power(self):
        """Проверяет возведение в степень."""
        self.assertEqual(translate("@{pow 2.0 3.0}"), 8.0)

    def test_constant(self):
        """Проверяет использование константы."""
        result = translate("def price := 100.0 @{+ price 20.0}")
        self.assertEqual(result, 120.0)

    def test_integer_operand(self):
        """Проверяет целое число в выражении."""
        result = translate("def price := 100.0 @{+ price 1}")
        self.assertEqual(result, 101.0)

    def test_array_constant(self):
        """Проверяет константу с массивом."""
        result = translate("def nums := (30.0, 10.0) @{sort nums}")
        self.assertEqual(result, [10.0, 30.0])

    def test_nested_expression(self):
        """Проверяет вложенные выражения."""
        result = translate("@{+ @{pow 2.0 3.0} 10.0}")
        self.assertEqual(result, 18.0)

    def test_expression_in_array(self):
        """Проверяет выражение внутри массива."""
        result = translate("(10.0, @{+ 20.0 30.0})")
        self.assertEqual(result, [10.0, 50.0])

    def test_constant_expression(self):
        """Проверяет вычисление значения константы."""
        result = translate("def a := @{+ 2.0 3.0} @{pow a 2.0}")
        self.assertEqual(result, 25.0)

    def test_unknown_constant(self):
        """Проверяет необъявленную константу."""
        with self.assertRaises(VisitError):
            translate("@{+ price 10.0}")

    def test_duplicate_constant(self):
        """Проверяет повторное объявление константы."""
        with self.assertRaises(VisitError):
            translate("def a := 10.0 def a := 20.0 30.0")

    def test_invalid_add(self):
        """Проверяет сложение неправильных типов."""
        with self.assertRaises(VisitError):
            translate("@{+ 'hello' 10.0}")

    def test_invalid_sort(self):
        """Проверяет сортировку числа."""
        with self.assertRaises(VisitError):
            translate("@{sort 10.0}")

    def test_invalid_power(self):
        """Проверяет неправильный аргумент степени."""
        with self.assertRaises(VisitError):
            translate("@{pow 'hello' 2.0}")