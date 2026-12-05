"""Модуль для работы с пользователями (сотрудниками)."""
from typing import Any


def add_user(users: list[dict[str, Any]], full_name: str, department: str,
             position: str, new_id: int) -> None:
    """Добавить нового пользователя."""
    users.append({
        "id": new_id,
        "full_name": full_name,
        "department": department,
        "position": position,
    })


def find_user(users: list[dict[str, Any]], query: str) -> list[dict[str, Any]]:
    """Найти пользователей по подстроке в ФИО."""
    query_lower = query.lower()
    return [u for u in users if query_lower in u["full_name"].lower()]


def get_user_by_id(users: list[dict[str, Any]],
                   user_id: int) -> dict[str, Any] | None:
    """Получить пользователя по идентификатору."""
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def list_users(users: list[dict[str, Any]]) -> None:
    """Вывести список всех пользователей."""
    if not users:
        print("Список пользователей пуст.")
        return
    print(f"{'ID':<4} {'ФИО':<30} {'Отдел':<20} {'Должность'}")
    print("-" * 80)
    for user in users:
        print(
            f"{user['id']:<4} {user['full_name']:<30} {user['department']:<20} {user['position']}")
