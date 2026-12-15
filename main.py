"""Точка запуска приложения. Меню и взаимодействие с пользователем."""
from datetime import date

from models.programs import add_program, get_program_by_id, list_programs
from models.users import add_user, get_user_by_id, list_users
from models.licenses import License, add_license, get_licenses_for_user, list_licenses
from storage import load_programs, load_users, load_licenses, save_data
from utils import input_date, input_int, next_id

PROGRAMS_FILE = "data/programs.json"
USERS_FILE = "data/users.json"
LICENSES_FILE = "data/licenses.json"


def show_license_details(lic: License) -> None:
    print("ОТЧЁТ ПО ЛИЦЕНЗИИ")
    print(f"Программа: {lic.program.name}")
    print(f"Вендор: {lic.program.vendor}")
    print(f"Тип: {lic.program.program_type}")
    print(f"Лицензионный ключ: {lic.license_key}")
    print(f"Пользователь: {lic.user.full_name}")
    print(f"Отдел: {lic.user.department}")
    print(f"Период: {lic.start_date} — {lic.end_date}")


def main() -> None:
    try:
        programs = load_programs(PROGRAMS_FILE)
        users = load_users(USERS_FILE)
        licenses = load_licenses(LICENSES_FILE, programs, users)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Ошибка загрузки данных: {error}")
        return

    while True:
        print("\n Система учета лицензий ПО ")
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
            try:
                save_data(PROGRAMS_FILE, programs)
            except OSError as error:
                programs.pop()
                print(f"Ошибка сохранения: {error}")
                continue
            print("Программа добавлена.")
        elif choice == 3:
            list_users(users)
        elif choice == 4:
            full_name = input("ФИО: ")
            department = input("Отдел: ")
            position = input("Должность: ")
            add_user(users, full_name, department, position, next_id(users))
            try:
                save_data(USERS_FILE, users)
            except OSError as error:
                users.pop()
                print(f"Ошибка сохранения: {error}")
                continue
            print("Пользователь добавлен.")
        elif choice == 5:
            list_licenses(licenses)
        elif choice == 6:
            program_id = input_int("ID программы: ")
            program = get_program_by_id(programs, program_id)
            if program is None:
                print("Программа с таким ID не найдена.")
                continue
            user_id = input_int("ID пользователя: ")
            user = get_user_by_id(users, user_id)
            if user is None:
                print("Пользователь с таким ID не найден.")
                continue
            key = input("Лицензионный ключ: ")
            start = input_date("Дата начала (ГГГГ-ММ-ДД): ")
            end = input_date("Дата окончания (ГГГГ-ММ-ДД): ")
            try:
                add_license(licenses, program, user, key, start, end, next_id(licenses))
            except ValueError as error:
                print(error)
                continue
            try:
                save_data(LICENSES_FILE, licenses)
            except OSError as error:
                licenses.pop()
                print(f"Ошибка сохранения: {error}")
                continue
            print("Лицензия добавлена.")
        elif choice in (7, 8):
            lic_id = input_int("ID лицензии: ")
            lic = next((item for item in licenses if item.id == lic_id), None)
            if lic is None:
                print("Лицензия не найдена.")
                continue
            if choice == 7:
                show_license_details(lic)
            today = date.today()
            print(f"Статус срока: {lic.check_license_period(today)}")
            print(f"Осталось дней: {lic.calculate_days_left(today)}")
            print(f"Срочность: {lic.get_renewal_urgency(today)}")
        elif choice == 9:
            user_id = input_int("ID пользователя: ")
            user_licenses = get_licenses_for_user(licenses, user_id)
            if not user_licenses:
                print("У пользователя нет лицензий.")
                continue
            list_licenses(user_licenses)
        elif choice == 0:
            print("До свидания!")
            break
        else:
            print("Неизвестный пункт меню.")


if __name__ == "__main__":
    main()
