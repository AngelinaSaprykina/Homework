import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class TestMain(unittest.TestCase):
    """Проверяет интерфейс командной строки."""

    def test_output(self):
        """Проверяет создание JSON-файла."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "result.json"

            result = subprocess.run(
                [sys.executable, "-m", "src.main",
                 "--output", str(path)],
                input="(10.0, 20.0)",
                text=True,
                capture_output=True
            )

            self.assertEqual(result.returncode, 0)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data, [10.0, 20.0])

    def test_syntax_error(self):
        """Проверяет обработку синтаксической ошибки."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "result.json"

            result = subprocess.run(
                [sys.executable, "-m", "src.main",
                 "--output", str(path)],
                input="(10.0 20.0)",
                text=True,
                capture_output=True
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(path.exists())

    def test_missing_argument(self):
        """Проверяет отсутствие обязательного ключа."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main"],
            input="10.0",
            text=True,
            capture_output=True
        )

        self.assertNotEqual(result.returncode, 0)