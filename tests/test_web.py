import os
from datetime import date
from unittest.mock import patch

import django
import pytest
from django.test import Client, override_settings

from models import License, Program, User
from storage import save_data


@pytest.fixture
def client(tmp_path):
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    django.setup()
    program = Program(7, "Editor <Pro>", "Studio", "Графика")
    user = User(3, "Анна Иванова", "Дизайн", "Дизайнер")
    lic = License(8, program, user, "SECRET-1234", date(2026, 1, 1), date(2026, 2, 1))
    for name, item in [("programs", program), ("users", user), ("licenses", lic)]:
        save_data(str(tmp_path / "data" / f"{name}.json"), [item])
    with override_settings(BASE_DIR=tmp_path, ALLOWED_HOSTS=["testserver"], DEBUG=False):
        yield Client()


@pytest.mark.parametrize("path, expected", [
    ("/", "Учёт лицензий ПО"),
    ("/programs/", 'href="/programs/7/"'),
    ("/programs/7/", 'href="/licenses/8/"'),
    ("/licenses/", "Анна Иванова"),
    ("/licenses/8/", 'href="/programs/7/"'),
])
def test_pages(client, path, expected):
    response = client.get(path)
    assert response.status_code == 200
    html = response.content.decode()
    assert expected in html
    assert "SECRET" not in html
    assert "Editor <Pro>" not in html
    if path != "/":
        assert "Editor &lt;Pro&gt;" in html
    for url in ["/", "/programs/", "/licenses/"]:
        assert f'href="{url}"' in html


@pytest.mark.parametrize("path, message", [
    ("/programs/999/", "Программа не найдена"),
    ("/licenses/999/", "Лицензия не найдена"),
    ("/licenses/text/", "Страница не найдена"),
    ("/nonexistent/", "Страница не найдена"),
])
def test_missing(client, path, message):
    response = client.get(path)
    assert response.status_code == 404
    assert message in response.content.decode()


@pytest.mark.parametrize("today, message", [
    (date(2025, 12, 31), "Срок действия ещё не начался"),
    (date(2026, 2, 1), "срок истекает сегодня"),
    (date(2026, 2, 2), "лицензия просрочена"),
])
def test_period(client, today, message):
    with patch("licenses.views.localdate", return_value=today):
        assert message in client.get("/licenses/8/").content.decode()
