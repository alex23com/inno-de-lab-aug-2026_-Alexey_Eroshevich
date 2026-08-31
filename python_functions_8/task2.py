import time
from typing import Callable, Any

# Объявление констант для логирования APM
PERFORMANCE_LOG_PREFIX = "[PERF_LOG]"
TIME_DECIMALS = 8


def performance_logger(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор для автоматического замера времени работы функций.

    Вычисляет длительность выполнения целевой функции с точностью до
    заданного количества знаков после запятой в константе.

    Args:
        func (Callable): Оригинальная аналитическая функция.

    Returns:
        Callable: Обернутая функция, выполняющая замер времени.
    """

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        execution_time = time.perf_counter() - start_time

        # Вывод сообщения с форматированием точности
        print(f"{PERFORMANCE_LOG_PREFIX} Функция '{func.__name__}' выполнена "
              f"за {execution_time:.4f} сек.")
        return result

    return wrapper


@performance_logger
def get_sorted_report(genres_data: list[dict[str, str | float]]) -> list[dict[str, str | float]]:
    """Формирует отсортированный по убыванию выручки отчет по жанрам.

    Args:
        genres_data (list[dict]): Неотсортированный список словарей телеметрии.

    Returns:
        list[dict]: Отсортированный список по ключу total_sales.
    """
    return sorted(genres_data, key=lambda x: float(x.get("total_sales", 0.0)), reverse=True)


# --- Блок тестирования функционала ---
if __name__ == "__main__":
    print("=== ТЕСТИРОВАНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ===")

    # Набор 1 (Стандартный)
    dataset_1 = [
        {"category": "Action", "total_sales": 4311.85},
        {"category": "Animation", "total_sales": 4656.30},
        {"category": "Children", "total_sales": 3655.55}
    ]

    # Набор 2 (С одинаковой выручкой)
    dataset_2 = [
        {"category": "Classics", "total_sales": 1200.10},
        {"category": "Comedy", "total_sales": 4000.00},
        {"category": "Documentary", "total_sales": 4000.00}
    ]

    # Набор 3 (Единичный элемент)
    dataset_3 = [
        {"category": "Drama", "total_sales": 500.00}
    ]

    for idx, dataset in enumerate([dataset_1, dataset_2, dataset_3], 1):
        print(f"\n--- ТЕСТ {idx} ---")
        sorted_res = get_sorted_report(dataset)
        print("Топ категорий по выручке:")
        for rank, item in enumerate(sorted_res, 1):
            print(f"{rank}. {item['category']}: {item['total_sales']}")
