"""Сотрудник и операции с коллекцией."""


class User:
    def __init__(self, user_id: int, full_name: str, department: str, position: str) -> None:
        self.id = user_id
        self.full_name = full_name
        self.department = department
        self.position = position

    def __str__(self) -> str:
        return f"{self.id}. {self.full_name} | {self.department} | {self.position}"

    def matches(self, query: str) -> bool:
        return query.casefold() in self.full_name.casefold()

    def to_dict(self) -> dict[str, int | str]:
        return {
            "id": self.id,
            "full_name": self.full_name,
            "department": self.department,
            "position": self.position,
        }


def add_user(users: list[User], full_name: str, department: str, position: str,
             new_id: int) -> User:
    user = User(new_id, full_name, department, position)
    users.append(user)
    return user


def find_user(users: list[User], query: str) -> list[User]:
    return [item for item in users if item.matches(query)]


def get_user_by_id(users: list[User], user_id: int) -> User | None:
    return next((item for item in users if item.id == user_id), None)


def list_users(users: list[User]) -> None:
    if not users:
        print("Список пользователей пуст.")
    for user in users:
        print(user)
