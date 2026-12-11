from lark import Transformer, v_args
from src.parser import parse

@v_args(inline=True)
class Translator(Transformer):
    """Преобразует дерево разбора в значения."""

    def __init__(self):
        """Создает словарь констант."""
        super().__init__()
        self.constants = {}

    def start(self, *values):
        """Возвращает итоговое значение."""
        return values[-1]

    def number(self, value):
        """Преобразует текст в вещественное число."""
        return float(value)

    def integer(self, value):
        """Преобразует текст в целое число."""
        return int(value)

    def string(self, value):
        """Удаляет кавычки из строки."""
        return value[1:-1]

    def array(self, *values):
        """Создает массив значений."""
        return list(values)

    def declaration(self, name, value):
        """Сохраняет значение константы."""
        if name in self.constants:
            raise ValueError(f"Константа {name} уже объявлена")

        self.constants[name] = value

    def constant(self, name):
        """Возвращает значение константы."""
        if name not in self.constants:
            raise ValueError(f"Константа {name} не объявлена")

        return self.constants[name]

    def expression(self, value):
        """Возвращает результат вычисления."""
        return value

    def add(self, left, right):
        """Выполняет сложение."""
        if not isinstance(left, (int, float)):
            raise ValueError("Сложение требует два числа")
        if not isinstance(right, (int, float)):
            raise ValueError("Сложение требует два числа")

        return left + right

    def sort(self, value):
        """Сортирует элементы массива."""
        if not isinstance(value, list):
            raise ValueError("sort требует массив")

        return sorted(value)

    def power(self, base, exponent):
        """Возводит число в степень."""
        if not isinstance(base, (int, float)):
            raise ValueError("pow требует два числа")
        if not isinstance(exponent, (int, float)):
            raise ValueError("pow требует два числа")

        return base ** exponent

def translate(text):
    """Разбирает и преобразует исходный текст."""
    tree = parse(text)
    translator = Translator()

    return translator.transform(tree)