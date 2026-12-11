import unittest

from lark.exceptions import UnexpectedInput
from src.parser import parse

class TestParser(unittest.TestCase):
    """Проверяет синтаксис языка."""

    def test_number(self):
        """Проверяет вещественное число."""
        self.assertIsNotNone(parse("10.5"))

    def test_negative_number(self):
        """Проверяет отрицательное число."""
        self.assertIsNotNone(parse("-10.5"))

    def test_positive_number(self):
        """Проверяет число со знаком плюс."""
        self.assertIsNotNone(parse("+10.5"))

    def test_string(self):
        """Проверяет строку."""
        self.assertIsNotNone(parse("'hello'"))

    def test_array(self):
        """Проверяет массив."""
        self.assertIsNotNone(parse("(10.0, 20.0)"))

    def test_nested_array(self):
        """Проверяет вложенный массив."""
        self.assertIsNotNone(parse("(10.0, (20.0, 30.0))"))

    def test_single_comment(self):
        """Проверяет однострочный комментарий."""
        self.assertIsNotNone(parse("# comment\n10.0"))

    def test_multiline_comment(self):
        """Проверяет многострочный комментарий."""
        self.assertIsNotNone(parse("--[[\ncomment\n]]\n10.0"))

    def test_declaration(self):
        """Проверяет объявление константы."""
        self.assertIsNotNone(parse("def price := 10.0 20.0"))

    def test_invalid_array(self):
        """Проверяет отсутствие запятой."""
        with self.assertRaises(UnexpectedInput):
            parse("(10.0 20.0)")

    def test_invalid_number(self):
        """Проверяет число без дробной части."""
        with self.assertRaises(UnexpectedInput):
            parse("10")

    def test_invalid_string(self):
        """Проверяет незакрытую строку."""
        with self.assertRaises(UnexpectedInput):
            parse("'hello")

    def test_invalid_name(self):
        """Проверяет неправильное имя константы."""
        with self.assertRaises(UnexpectedInput):
            parse("def Price := 10.0 20.0")

    def test_invalid_expression(self):
        """Проверяет отсутствие операнда."""
        with self.assertRaises(UnexpectedInput):
            parse("@{+ 10.0}")

    def test_invalid_comment(self):
        """Проверяет незакрытый комментарий."""
        with self.assertRaises(UnexpectedInput):
            parse("--[[ comment")