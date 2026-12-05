"""Модуль для работы с программами (ПО)."""
from typing import Any


def add_program(programs: list[dict[str, Any]], name: str, vendor: str,
                program_type: str, new_id: int) -> None:
    """Добавить новую программу в список."""
    programs.append({
        "id": new_id,
        "name": name,
        "vendor": vendor,
        "type": program_type,
    })


def find_program(programs: list[dict[str, Any]],
                 query: str) -> list[dict[str, Any]]:
    """Найти программы по подстроке в названии (без учёта регистра)."""
    query_lower = query.lower()
    return [p for p in programs if query_lower in p["name"].lower()]


def get_program_by_id(
        programs: list[dict[str, Any]], program_id: int) -> dict[str, Any] | None:
    """Получить программу по идентификатору."""
    for program in programs:
        if program["id"] == program_id:
            return program
    return None


def list_programs(programs: list[dict[str, Any]]) -> None:
    """Вывести список всех программ."""
    if not programs:
        print("Список программ пуст.")
        return
    print(f"{'ID':<4} {'Название':<25} {'Вендор':<15} {'Тип'}")
    print("-" * 70)
    for program in programs:
        print(
            f"{program['id']:<4} {program['name']:<25} {program['vendor']:<15} {program['type']}")
