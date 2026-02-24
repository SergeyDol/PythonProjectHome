from datetime import datetime
from typing import Any, Dict, List


def filter_by_state(operations: List[Dict[str, Any]], state: str = "EXECUTED") -> List[Dict[str, Any]]:
    """
    Фильтрует список операций по состоянию.
    """
    if not operations:
        return []

    target_state = state.upper().strip()
    filtered_operations = []

    possible_keys = ['state', 'State', 'STATE', 'status', 'Status', 'STATUS']

    for operation in operations:
        operation_state = None
        for key in possible_keys:
            if key in operation and operation[key]:
                operation_state = str(operation[key]).upper().strip()
                break

        if operation_state and operation_state == target_state:
            filtered_operations.append(operation)

    return filtered_operations


def sort_by_date(operations: List[Dict[str, Any]], reverse: bool = True) -> List[Dict[str, Any]]:
    """
    Сортирует список операций по дате.

    Args:
        operations: Список операций
        reverse: Если True - по убыванию, False - по возрастанию

    Returns:
        Отсортированный список операций
    """
    if not operations:
        return []

    def get_date_key(operation: Dict[str, Any]) -> datetime:
        """Вспомогательная функция для получения даты из операции."""
        date_str = operation.get("date")
        if date_str:
            try:
                return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            except (ValueError, TypeError):
                return datetime.min
        return datetime.min

    return sorted(operations, key=get_date_key, reverse=reverse)
