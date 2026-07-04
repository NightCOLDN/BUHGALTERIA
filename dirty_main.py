from datetime import datetime
# Импортируем абсолютно всё содержимое модулей
from application.salary import *
from application.db.people import *


def main() -> None:
    current_date = datetime.now().strftime("%Y-%m-%d")
    print(f"--- [Dirty Main] Отчет на дату: {current_date} ---")

    # Функции доступны напрямую, так как мы импортировали их через *
    calculate_salary()
    get_employees()


if __name__ == '__main__':
    main()
