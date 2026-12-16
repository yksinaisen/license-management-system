"""Лицензия на ПО и операции с коллекцией лицензий."""
from datetime import date

from .programs import Program
from .users import User


class License:
    def __init__(self, license_id: int, program: Program, user: User,
                 license_key: str, start_date: date, end_date: date,
                 status: str = "Активна") -> None:
        if end_date < start_date:
            raise ValueError("Дата окончания раньше даты начала.")
        self.id = license_id
        self.program = program
        self.user = user
        self.license_key = license_key
        self.start_date = start_date
        self.end_date = end_date
        self.status = status

    def __str__(self) -> str:
        return (f"{self.id}. {self.license_key} | {self.program.name} | "
                f"{self.user.full_name} | до {self.end_date}")

    def check_license_period(self, current_date: date) -> str:
        if current_date < self.start_date:
            return "Срок действия ещё не начался"
        if current_date > self.end_date:
            return "Срок действия истёк"
        return "Срок действия активен"

    def calculate_days_left(self, current_date: date) -> int:
        return (self.end_date - current_date).days

    def get_renewal_urgency(self, current_date: date) -> str:
        days = self.calculate_days_left(current_date)
        if days < 0:
            return "КРИТИЧНО: лицензия просрочена"
        if days == 0:
            return "КРИТИЧНО: срок истекает сегодня"
        if days <= 30:
            return "ВНИМАНИЕ: до окончания не более 30 дней"
        if days <= 90:
            return "НОРМА: до окончания не более 90 дней"
        return "OK: срок действия достаточный"

    def to_dict(self) -> dict[str, int | str]:
        return {
            "id": self.id,
            "program_id": self.program.id,
            "user_id": self.user.id,
            "license_key": self.license_key,
            "status": self.status,
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
        }


def add_license(licenses: list[License], program: Program, user: User,
                license_key: str, start_date: date, end_date: date,
                new_id: int) -> License:
    license_item = License(new_id, program, user, license_key, start_date, end_date)
    licenses.append(license_item)
    return license_item


def find_license_by_id(licenses: list[License], license_id: int) -> License | None:
    return next((lic for lic in licenses if lic.id == license_id), None)


def find_license_by_key(licenses: list[License], license_key: str) -> License | None:
    return next((lic for lic in licenses if lic.license_key == license_key), None)


def get_licenses_for_user(licenses: list[License], user_id: int) -> list[License]:
    return [lic for lic in licenses if lic.user.id == user_id]


def list_licenses(licenses: list[License]) -> None:
    if not licenses:
        print("Список лицензий пуст.")
    for lic in licenses:
        print(lic)
