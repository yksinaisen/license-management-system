from datetime import date

#Исходные данные (простые типы данных)
software_name = "Adobe Creative Cloud"
license_type = "Коммерческая"
license_cost = 45000.50
expiration_date = date(2026, 12, 31)
current_date = date(2026, 12, 5)
days_left = (expiration_date - current_date).days
is_active = True
quantity = 5

#Функция 1: Проверка статуса лицензии
def get_license_status(is_active, days_left):
    """Возвращает текстовый статус лицензии"""
    if not is_active:
        return "Лицензия деактивирована администратором"
    elif days_left > 0:
        return f"Лицензия активна, осталось {days_left} дн."
    else:
        return "Срок действия лицензии истек"

#Функция 2: Определение срочности продления

def get_renewal_urgency(days_left):
    """Анализирует, нужно ли срочно продлевать лицензию"""
    if days_left <= 0:
        return "КРИТИЧНО: Требуется немедленное продление"
    elif days_left <= 30:
        return "ВНИМАНИЕ: Требуется планирование продления"
    else:
        return "Продление не требуется"

#Функция 3: Расчет стоимости пакета
def calculate_total_cost(base_cost, quantity):
    """Рассчитывает общую стоимость с учетом количества"""
    total = base_cost * quantity
    return total

#Основной сценарий выполнения
total_cost = calculate_total_cost(license_cost, quantity)


print("ОТЧЕТ ПО ЛИЦЕНЗИИ (ПР1):")
print(f"Программное обеспечение: {software_name}")
print(f"Тип лицензии: {license_type}")
print(f"Статус: {get_license_status(is_active, days_left)}")
print(f"Срочность: {get_renewal_urgency(days_left)}")
print(f"Стоимость за 1 шт.: {license_cost} руб.")
print(f"Количество: {quantity} шт.")
print(f"Общая стоимость: {total_cost} руб.")
