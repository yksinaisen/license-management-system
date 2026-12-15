from models.users import User, add_user, find_user, get_user_by_id


def test_user_search() -> None:
    users: list[User] = []
    user = add_user(users, "Иванов Иван", "ИТ", "Инженер", 7)
    assert find_user(users, "ИВАНОВ") == [user]
    assert get_user_by_id(users, 7) is user
    assert get_user_by_id(users, 1) is None
    assert "Инженер" in str(user)
