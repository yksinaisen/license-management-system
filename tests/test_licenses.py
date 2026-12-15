"""Сроки, срочность и связи лицензий."""
from datetime import date, timedelta

import pytest

from models.licenses import License, add_license, find_license_by_key, get_licenses_for_user
from models.programs import Program
from models.users import User

START = date(2026, 1, 1)
END = date(2026, 12, 31)


@pytest.fixture
def lic() -> License:
    program = Program(1, "Photoshop", "Adobe", "Графика")
    user = User(1, "Анна", "Дизайн", "Дизайнер")
    return License(1, program, user, "KEY-1", START, END)


@pytest.mark.parametrize("day, expected", [
    (date(2025, 12, 31), "Срок действия ещё не начался"),
    (START, "Срок действия активен"),
    (date(2026, 6, 15), "Срок действия активен"),
    (END, "Срок действия активен"),
    (date(2027, 1, 1), "Срок действия истёк"),
])
def test_check_license_period(lic: License, day: date, expected: str) -> None:
    assert lic.check_license_period(day) == expected


@pytest.mark.parametrize("days, expected", [
    (-5, "КРИТИЧНО"), (0, "истекает сегодня"), (20, "ВНИМАНИЕ"),
    (30, "ВНИМАНИЕ"), (31, "НОРМА"), (90, "НОРМА"), (91, "OK"), (200, "OK"),
])
def test_get_renewal_urgency(lic: License, days: int, expected: str) -> None:
    assert expected in lic.get_renewal_urgency(END - timedelta(days=days))


def test_calculate_days_left(lic: License) -> None:
    assert lic.calculate_days_left(date(2026, 12, 5)) == 26


def test_get_licenses_for_user(lic: License) -> None:
    licenses = [lic]
    other = User(2, "Иван", "ИТ", "Инженер")
    office = Program(2, "Word", "Microsoft", "Офис")
    second = add_license(licenses, office, lic.user, "KEY-2", START, END, 2)
    add_license(licenses, lic.program, other, "KEY-3", START, END, 3)
    assert get_licenses_for_user(licenses, 1) == [lic, second]
    assert find_license_by_key(licenses, "KEY-2") is second
    assert "Анна" in str(second) and "Word" in str(second)


def test_invalid_period(lic: License) -> None:
    licenses: list[License] = []
    with pytest.raises(ValueError):
        add_license(licenses, lic.program, lic.user, "KEY", END, START, 1)
    assert not licenses
