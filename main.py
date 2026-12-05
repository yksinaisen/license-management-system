"""Точка запуска приложения. Меню и взаимодействие с пользователем."""
from datetime import date

from programs import add_program, get_program_by_id, list_programs
from users import add_user, get_user_by_id, list_users
from licenses import (
    add_license, calculate_days_left, check_license_period,
    get_renewal_urgency, get_licenses_for_user, list_licenses,
)
from storage import load_data, save_data
from utils import input_date, input_int, next_id

PROGRAMS_FILE = "data/programs.json"
USERS_FILE = "data/users.json"
LICENSES_FILE = "data/licenses.json"


def show_license_details(licenses, programs, users, license_id: int) -> None:
    """Вывести подробный отчёт по конкретной лицензии."""
    lic = next((item for item in licenses if item["id"] == license_id), None)
    if lic is None:
        print("Лицензия с таким ID не найдена.")
        return
    program = get_program_by_id(programs, lic["program_id"])
    user = get_user_by_id(users, lic["user_id"])
    start = date.fromisoformat(lic["start_date"])
    end = date.fromisoformat(lic["end_date"])
    today = date.today()
    days_left = calculate_days_left(end, today)

    print("=" * 55)
    print("        ОТЧЁТ ПО ЛИЦЕНЗИИ")
    print("=" * 55)
    print(f"Программа      : {program['name'] if program else '(не найдена)'}")
    print(f"Вендор         : {program['vendor'] if program else '—'}")
    print(f"Тип            : {program['type'] if program else '—'}")
    print("-" * 55)
    print(f"Лицензионный ключ : {lic['license_key']}")
    print(f"Пользователь   : {user['full_name'] if user else '(не найден)'}")
    print(f"Отдел          : {user['department'] if user else '—'}")
    print("-" * 55)
    print(f"Срок действия  : {check_license_period(start, end, today)}")
    print(f"Осталось дней  : {days_left}")
    print(f"Срочность      : {get_renewal_urgency(days_left)}")
    print("=" * 55)


def main() -> None:
    """Основной цикл меню приложения."""
    programs = load_data(PROGRAMS_FILE)
    users = load_data(USERS_FILE)
    licenses = load_data(LICENSES_FILE)

    while True:
        print("\n=== Система учета лицензий ПО ===")
        print("1. Показать программы")
        print("2. Добавить программу")
        print("3. Показать пользователей")
        print("4. Добавить пользователя")
        print("5. Показать лицензии")
        print("6. Добавить лицензию")
        print("7. Подробный отчёт по лицензии")
        print("8. Проверить срок действия лицензии")
        print("9. Лицензии конкретного пользователя")
        print("0. Выход")

        choice = input_int("Выберите действие: ")

        if choice == 1:
            list_programs(programs)
        elif choice == 2:
            name = input("Название программы: ")
            vendor = input("Вендор: ")
            p_type = input("Тип ПО: ")
            add_program(programs, name, vendor, p_type, next_id(programs))
            save_data(PROGRAMS_FILE, programs)
            print("Программа добавлена.")
        elif choice == 3:
            list_users(users)
        elif choice == 4:
            full_name = input("ФИО: ")
            department = input("Отдел: ")
            position = input("Должность: ")
            add_user(users, full_name, department, position, next_id(users))
            save_data(USERS_FILE, users)
            print("Пользователь добавлен.")
        elif choice == 5:
            list_licenses(licenses, programs, users)
        elif choice == 6:
            program_id = input_int("ID программы: ")
            if get_program_by_id(programs, program_id) is None:
                print("Программа с таким ID не найдена.")
                continue
            user_id = input_int("ID пользователя: ")
            if get_user_by_id(users, user_id) is None:
                print("Пользователь с таким ID не найден.")
                continue
            key = input("Лицензионный ключ: ")
            start = input_date("Дата начала (ГГГГ-ММ-ДД): ")
            end = input_date("Дата окончания (ГГГГ-ММ-ДД): ")
            add_license(licenses, program_id, user_id, key, start, end,
                        next_id(licenses))
            save_data(LICENSES_FILE, licenses)
            print("Лицензия добавлена.")
        elif choice == 7:
            lic_id = input_int("ID лицензии: ")
            show_license_details(licenses, programs, users, lic_id)
        elif choice == 8:
            lic_id = input_int("ID лицензии: ")
            lic = next(
                (item for item in licenses if item["id"] == lic_id), None)
            if lic is None:
                print("Лицензия не найдена.")
                continue
            start = date.fromisoformat(lic["start_date"])
            end = date.fromisoformat(lic["end_date"])
            today = date.today()
            days_left = calculate_days_left(end, today)
            print(f"Статус срока: {check_license_period(start, end, today)}")
            print(f"Осталось дней: {days_left}")
            print(f"Срочность: {get_renewal_urgency(days_left)}")
        elif choice == 9:
            user_id = input_int("ID пользователя: ")
            user_licenses = get_licenses_for_user(licenses, user_id)
            if not user_licenses:
                print("У пользователя нет лицензий.")
                continue
            list_licenses(user_licenses, programs, users)
        elif choice == 0:
            print("До свидания!")
            break
        else:
            print("Неизвестный пункт меню.")


if __name__ == "__main__":
    main()
