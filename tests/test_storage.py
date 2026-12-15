import json
from datetime import date
from pathlib import Path

import pytest

from main import main
from storage import load_programs, load_users, load_licenses


def test_menu_and_reload(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                         capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.chdir(tmp_path)
    answers = iter([
        "2", "Word", "Microsoft", "Офис", "4", "Анна", "ИТ", "Инженер",
        "6", "1", "1", "TEST", "2026-01-01", "2026-12-31", "0",
        "1", "3", "5", "7", "1", "8", "1", "9", "1", "0",
    ])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    main()
    main()
    output = capsys.readouterr().out
    assert "Вендор: Microsoft" in output and "Пользователь: Анна" in output
    assert output.count("Срочность:") == 2
    programs = load_programs("data/programs.json")
    users = load_users("data/users.json")
    filename = "data/licenses.json"
    lic, = load_licenses(filename, programs, users)
    assert lic.program is programs[0] and lic.user is users[0]
    assert lic.end_date == date(2026, 12, 31)
    row, = json.loads(Path(filename).read_text(encoding="utf-8"))
    assert row["program_id"] == row["user_id"] == 1
    assert row["license_key"] == "TEST"
    with pytest.raises(ValueError, match="отсутствует"):
        load_licenses(filename, programs, [])


def test_invalid_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                      capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.chdir(tmp_path)
    path = Path("data/users.json")
    path.parent.mkdir()
    path.write_text("[", encoding="utf-8")
    main()
    assert "Ошибка загрузки" in capsys.readouterr().out
    assert path.read_text(encoding="utf-8") == "["
