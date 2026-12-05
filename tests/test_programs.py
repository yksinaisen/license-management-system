"""Тесты модуля programs."""
from programs import add_program, find_program, get_program_by_id


def test_add_program():
    programs = []
    add_program(programs, "Photoshop", "Adobe", "Графическое", 1)
    assert len(programs) == 1
    assert programs[0]["name"] == "Photoshop"


def test_find_program():
    programs = []
    add_program(programs, "Adobe Photoshop", "Adobe", "Графическое", 1)
    add_program(programs, "Microsoft Word", "Microsoft", "Офисное", 2)
    result = find_program(programs, "photoshop")
    assert len(result) == 1
    assert result[0]["id"] == 1


def test_get_program_by_id():
    programs = []
    add_program(programs, "Photoshop", "Adobe", "Графическое", 1)
    assert get_program_by_id(programs, 1)["name"] == "Photoshop"
    assert get_program_by_id(programs, 99) is None
