"""Модуль для сохранения и загрузки данных проекта в JSON-файлах."""
import json
from typing import Any


def load_data(filename: str) -> list[dict[str, Any]]:
    """Загрузить данные из JSON-файла.

    При отсутствии файла или некорректном JSON возвращает пустой список.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_data(filename: str, data: list[dict[str, Any]]) -> None:
    """Сохранить данные в JSON-файл."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
