"""Вспомогательные функции: безопасный ввод данных."""
from collections.abc import Sequence
from datetime import date, datetime

from models import License, Program, User


def input_int(prompt: str) -> int:
    """Запросить у пользователя целое число с повтором при ошибке."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")


def input_date(prompt: str) -> date:
    """Запросить у пользователя дату в формате ГГГГ-ММ-ДД."""
    while True:
        try:
            text = input(prompt).strip()
            return datetime.strptime(text, "%Y-%m-%d").date()
        except ValueError:
            print("Ошибка: введите дату в формате ГГГГ-ММ-ДД (например, 2026-12-31).")


def next_id(items: Sequence[Program | User | License]) -> int:
    """Вернуть следующий свободный идентификатор."""
    if not items:
        return 1
    return max(item.id for item in items) + 1
