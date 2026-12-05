"""Модуль для работы с лицензиями: проверка срока, статуса, срочности продления."""
from datetime import date
from typing import Any


def add_license(licenses: list[dict[str, Any]], program_id: int, user_id: int,
                license_key: str, start_date: date, end_date: date,
                new_id: int) -> None:
    """Добавить новую лицензию."""
    licenses.append({
        "id": new_id,
        "program_id": program_id,
        "user_id": user_id,
        "license_key": license_key,
        "status": "Активна",
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
    })


def check_license_period(start_date: date, end_date: date,
                         current_date: date) -> str:
    """Проверить срок действия лицензии."""
    if current_date < start_date:
        return "Срок действия ещё не начался"
    if current_date > end_date:
        return "Срок действия истёк"
    return "Срок действия активен"


def get_renewal_urgency(days_left: int) -> str:
    """Определить срочность продления лицензии."""
    if days_left <= 0:
        return "КРИТИЧНО: лицензия просрочена"
    if days_left <= 30:
        return "ВНИМАНИЕ: менее 30 дней до окончания"
    if days_left <= 90:
        return "НОРМА: менее 90 дней до окончания"
    return "OK: срок действия достаточный"


def calculate_days_left(end_date: date, current_date: date) -> int:
    """Рассчитать количество оставшихся дней."""
    return (end_date - current_date).days


def find_license_by_key(licenses: list[dict[str, Any]],
                        license_key: str) -> dict[str, Any] | None:
    """Найти лицензию по ключу."""
    for license_item in licenses:
        if license_item["license_key"] == license_key:
            return license_item
    return None


def get_licenses_for_user(licenses: list[dict[str, Any]],
                          user_id: int) -> list[dict[str, Any]]:
    """Получить все лицензии пользователя."""
    return [lic for lic in licenses if lic["user_id"] == user_id]


def list_licenses(licenses: list[dict[str, Any]], programs: list[dict[str, Any]],
                  users: list[dict[str, Any]]) -> None:
    """Вывести список всех лицензий с расшифровкой программы и пользователя."""
    if not licenses:
        print("Список лицензий пуст.")
        return
    print(f"{'ID':<4} {'Ключ':<25} {'Программа':<20} {'Пользователь':<25} {'Окончание'}")
    print("-" * 100)
    for lic in licenses:
        program = next(
            (p for p in programs if p["id"] == lic["program_id"]), None)
        user = next((u for u in users if u["id"] == lic["user_id"]), None)
        program_name = program["name"] if program else "(не найдена)"
        user_name = user["full_name"] if user else "(не найден)"
        print(f"{lic['id']:<4} {lic['license_key']:<25} {program_name:<20} "
              f"{user_name:<25} {lic['end_date']}")
