from typing import Any

# Константа базового значения индекса
DEFAULT_RETURN_INDEX_BASE = 10.0


def calculate_overdue_fine(film_name: str, days_overdue: Any, fine_rate: float) -> tuple[float, float] | None:
    """Рассчитывает штраф за просрочку и технический индекс оборачиваемости.

    Безопасно перехватывает ошибки преобразования типов, нулевых значений
    и некорректных структур данных.

    Args:
        film_name (str): Название киноленты.
        days_overdue (Any): Сырые данные о количестве дней просрочки.
        fine_rate (float): Ставка штрафа за один день.

    Returns:
        tuple[float, float] | None: Возвращает кортеж (total_fine, return_index)
            в случае успеха, или None при перехвате исключений.
    """
    try:
        numeric_days = float(days_overdue)
        total_fine = numeric_days * fine_rate
        return_index = DEFAULT_RETURN_INDEX_BASE / numeric_days

        print(f"Фильм: '{film_name}' | Итоговый штраф: {total_fine}$ | Индекс: {return_index}")
        return total_fine, return_index

    except TypeError as e:
        print(f"[ОШИБКА ТИПА] Некорректный тип данных для '{film_name}': {e}")
        return None
    except ValueError as e:
        print(f"[ОШИБКА ЗНАЧЕНИЯ] Невозможно преобразовать дни в число для '{film_name}': {e}")
        return None
    except ZeroDivisionError as e:
        print(f"[ОШИБКА ДЕЛЕНИЯ НА НОЛЬ] Возврат без просрочки для '{film_name}': {e}")
        return None
    finally:
        print("--- Проверка транзакции возврата завершена ---")


# --- Блок тестирования функционала ---
if __name__ == "__main__":
    print("=== ПРОВЕРКА ВОЗВРАТОВ ===")

    # 1. Успешный расчет
    calculate_overdue_fine("Matrix", 5, 1.5)
    print()

    # 2. ValueError
    calculate_overdue_fine("Inception", "пять", 2.0)
    print()

    # 3. ZeroDivisionError
    calculate_overdue_fine("Avatar", 0, 2.5)
    print()

    # 4. TypeError
    calculate_overdue_fine("Interstellar", [3, ], 3.0)
