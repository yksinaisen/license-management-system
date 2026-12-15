"""Чтение и запись файлов ПР2 с восстановлением связей между объектами."""
import json
from collections.abc import Iterable
from datetime import date
from pathlib import Path
from typing import Any

from models import License, Program, User


def load_data(filename: str) -> list[dict[str, Any]]:
    try:
        with open(filename, encoding="utf-8") as file:
            rows = json.load(file)
    except FileNotFoundError:
        return []
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError(f"{filename}: ожидается список записей.")
    ids = [row["id"] for row in rows]
    if any(type(value) is not int for value in ids) or len(set(ids)) != len(ids):
        raise ValueError(f"{filename}: нужны уникальные целочисленные ID.")
    return rows


def load_programs(filename: str) -> list[Program]:
    return [Program(row["id"], row["name"], row["vendor"], row["type"])
            for row in load_data(filename)]


def load_users(filename: str) -> list[User]:
    return [User(row["id"], row["full_name"], row["department"], row["position"])
            for row in load_data(filename)]


def load_licenses(filename: str, programs: list[Program], users: list[User]) -> list[License]:
    by_program = {program.id: program for program in programs}
    by_user = {user.id: user for user in users}
    licenses = []
    for row in load_data(filename):
        program = by_program.get(row["program_id"])
        user = by_user.get(row["user_id"])
        if program is None or user is None:
            raise ValueError(f"Лицензия {row['id']}: отсутствует программа или пользователь.")
        licenses.append(License(
            row["id"], program, user, row["license_key"],
            date.fromisoformat(row["start_date"]), date.fromisoformat(row["end_date"]),
            row.get("status", "Активна"),
        ))
    return licenses


def save_data(filename: str, data: Iterable[Program | User | License]) -> None:
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".json.tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump([item.to_dict() for item in data], file, ensure_ascii=False, indent=2)
    temporary.replace(path)
