import argparse
import json
import sys

from lark.exceptions import UnexpectedInput, VisitError
from src.translator import translate

def save_json(data, path):
    """Сохраняет результат в JSON-файл."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4,
                  allow_nan=False)

def main():
    """Запускает транслятор из командной строки."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    try:
        text = sys.stdin.read()
        result = translate(text)
        save_json(result, args.output)

    except UnexpectedInput as error:
        print("Синтаксическая ошибка:", file=sys.stderr)
        print(error, file=sys.stderr)
        return 1

    except VisitError as error:
        print(error.orig_exc, file=sys.stderr)
        return 1

    except (ValueError, TypeError, OSError) as error:
        print(error, file=sys.stderr)
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())