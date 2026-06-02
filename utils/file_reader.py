from pathlib import Path


def read_text(filename):

    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError(
            f"Файл {filename} не знайдено"
        )

    return path.read_text(encoding="utf-8")