from pathlib import Path
from lark import Lark

def create_parser():
    """Создает синтаксический анализатор"""
    grammar_path = Path(__file__).with_name("grammar.lark")
    grammar = grammar_path.read_text(encoding="utf-8")

    return Lark(grammar, parser="lalr", maybe_placeholders=False)

def parse(text):
    """Проверяет текст и возвращает дерево разбора"""
    parser = create_parser()
    return parser.parse(text)