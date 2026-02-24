from typing import Any, Dict, List

# Импортируем только то, что реально используется
from src.file_reader import detect_file_type_and_read
from src.generators import filter_by_currency
from src.processing import filter_by_state, sort_by_date
from src.utils import process_bank_operations, process_bank_search  # Добавлены эти импорты
from src.widget import display_transactions


def main_menu() -> str:
    """Отображает главное меню и возвращает выбор пользователя."""
    print("\n" + "=" * 50)
    print("ГЛАВНОЕ МЕНЮ")
    print("=" * 50)
    # ИСПРАВЛЕНО: убран f-string
    print("Добро пожаловать в программу банковских операций")
    print("\n1. Показать все транзакции")
    print("2. Показать транзакции по статусу")
    print("3. Показать транзакции по дате")
    print("4. Показать транзакции по валюте")
    print("5. Поиск по описанию")
    print("6. Статистика по категориям")
    print("0. Выход")
    print("=" * 50)

    choice = input("Выберите пункт меню: ")
    return choice


def load_transactions() -> List[Dict[str, Any]]:
    """Загружает транзакции из файла."""
    file_path = input("Введите путь к файлу с транзакциями: ")
    transactions = detect_file_type_and_read(file_path)

    if not transactions:
        print("Не удалось загрузить транзакции. Проверьте путь к файлу.")
        return []

    print(f"Загружено {len(transactions)} транзакций")
    return transactions


def filter_transactions_by_status(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Фильтрует транзакции по статусу."""
    print("\nДоступные статусы: EXECUTED, CANCELED, PENDING")
    status = input("Введите статус для фильтрации: ").upper()

    filtered = filter_by_state(transactions, status)
    print(f"Найдено {len(filtered)} транзакций со статусом {status}")
    return filtered


def filter_transactions_by_date(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Сортирует транзакции по дате."""
    print("\n1. Сначала новые")
    print("2. Сначала старые")
    choice = input("Выберите порядок сортировки: ")

    reverse = choice == "1"
    sorted_trans = sort_by_date(transactions, reverse)
    print("Транзакции отсортированы по дате")
    return sorted_trans


def filter_transactions_by_currency(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Фильтрует транзакции по валюте."""
    currency = input("Введите код валюты (например, USD, EUR, RUB): ").upper()

    filtered = list(filter_by_currency(transactions, currency))
    print(f"Найдено {len(filtered)} транзакций в валюте {currency}")
    return filtered


def search_transactions(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Ищет транзакции по описанию."""
    search_term = input("Введите строку для поиска в описании: ")

    results = process_bank_search(transactions, search_term)
    print(f"Найдено {len(results)} транзакций по запросу '{search_term}'")
    return results


def show_category_stats(transactions: List[Dict[str, Any]]) -> None:
    """Показывает статистику по категориям."""
    categories_input = input("Введите категории через запятую: ")
    categories = [cat.strip() for cat in categories_input.split(",")]

    stats = process_bank_operations(transactions, categories)
    print("\nСтатистика по категориям:")
    for category, count in stats.items():
        print(f"  {category}: {count}")


def main():
    """Главная функция программы."""
    transactions = []

    while True:
        choice = main_menu()

        if choice == "0":
            print("Программа завершена")
            break

        elif choice == "1":
            if not transactions:
                transactions = load_transactions()
            display_transactions(transactions)

        elif choice == "2":
            if not transactions:
                transactions = load_transactions()
            filtered = filter_transactions_by_status(transactions)
            display_transactions(filtered)

        elif choice == "3":
            if not transactions:
                transactions = load_transactions()
            sorted_trans = filter_transactions_by_date(transactions)
            display_transactions(sorted_trans)

        elif choice == "4":
            if not transactions:
                transactions = load_transactions()
            filtered = filter_transactions_by_currency(transactions)
            display_transactions(filtered)

        elif choice == "5":
            if not transactions:
                transactions = load_transactions()
            results = search_transactions(transactions)
            display_transactions(results)

        elif choice == "6":
            if not transactions:
                transactions = load_transactions()
            show_category_stats(transactions)

        else:
            print("Неверный выбор. Пожалуйста, выберите пункт от 0 до 6.")


if __name__ == "__main__":
    main()
