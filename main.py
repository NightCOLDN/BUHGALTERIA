from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
from art import tprint
tprint("BUHGALTERIA")  # Выведет на экран огромную стильную надпись

def main() -> None:
    # Получаем текущую дату в красивом текстовом формате (ГГГГ-ММ-ДД)
    current_date = datetime.now().strftime("%Y-%m-%d")
    print(f"--- Отчет бухгалтерии на дату: {current_date} ---")

    # Вызов импортированных функций
    calculate_salary()
    get_employees()


if __name__ == '__main__':
    main()
