"""Тесты модуля licenses."""
from datetime import date

from licenses import (
    add_license,
    calculate_days_left,
    check_license_period,
    get_renewal_urgency,
    get_licenses_for_user,
)


def test_check_license_period_active():
    assert check_license_period(
        date(2026, 1, 1), date(2026, 12, 31), date(2026, 6, 15)
    ) == "Срок действия активен"


def test_check_license_period_expired():
    assert check_license_period(
        date(2025, 1, 1), date(2025, 12, 31), date(2026, 6, 15)
    ) == "Срок действия истёк"


def test_get_renewal_urgency_critical():
    assert "КРИТИЧНО" in get_renewal_urgency(-5)


def test_get_renewal_urgency_warning():
    assert "ВНИМАНИЕ" in get_renewal_urgency(20)


def test_get_renewal_urgency_ok():
    assert "OK" in get_renewal_urgency(200)


def test_calculate_days_left():
    assert calculate_days_left(date(2026, 12, 31), date(2026, 12, 5)) == 26


def test_get_licenses_for_user():
    licenses = []
    add_license(licenses, 1, 1, "KEY-1", date(2026, 1, 1), date(2026, 12, 31), 1)
    add_license(licenses, 2, 1, "KEY-2", date(2026, 1, 1), date(2026, 12, 31), 2)
    add_license(licenses, 1, 2, "KEY-3", date(2026, 1, 1), date(2026, 12, 31), 3)
    user_licenses = get_licenses_for_user(licenses, 1)
    assert len(user_licenses) == 2
