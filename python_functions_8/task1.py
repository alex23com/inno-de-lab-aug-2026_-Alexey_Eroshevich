# Объявление глобальной константы на уровне модуля
MAX_RENTAL_BATCH_LIMIT = 150.0


def calculate_rental_batch(quantity: int, rental_rate: float, discount: float = 0.0) -> tuple[float, bool]:
    """Рассчитывает стоимость партии дисков с учетом жанровой скидки.

    Логика функции проверяет суммарную стоимость на превышение лимита
    автоматического одобрения заказов.

    Args:
        quantity (int): Количество арендуемых дисков в партии.
        rental_rate (float): Базовая стоимость аренды одного диска.
        discount (float, optional): Процентная скидка (например, 0.1 для 10%).
            По умолчанию 0.0.

    Returns:
        tuple[float, bool]: Кортеж, содержащий:
            - final_sum (float): Итоговая сумма заказа после скидки.
            - is_limit_exceeded (bool): Флаг превышения установленного лимита.
    """
    final_sum = round(quantity * rental_rate * (1 - discount), 2)
    is_limit_exceeded = final_sum > MAX_RENTAL_BATCH_LIMIT
    return final_sum, is_limit_exceeded


# --- Блок тестирования функционала ---
if __name__ == "__main__":
    print("=== ОТЧЕТ ПО ПАРТИЯМ АРЕНДЫ ===")

    # Партия 1: Вызов с позиционными аргументами
    sum1, limit1 = calculate_rental_batch(30, 2.99)
    print(f"Партия 1 (Academy Dinosaur): Сумма {sum1}$. Превышение лимита: {limit1}")

    # Партия 2: Вызов с именованными аргументами
    sum2, limit2 = calculate_rental_batch(quantity=40, rental_rate=4.99, discount=0.10)
    print(f"Партия 2 (Affair Prejudice): Сумма {sum2}$. Превышение лимита: {limit2}")

    # Партия 3: Вызов без скидки
    sum3, limit3 = calculate_rental_batch(10, 1.99)
    print(f"Партия 3 (Agent Truman): Сумма {sum3}$. Превышение лимита: {limit3}")

    # Партия 4: Вызов со скидкой 20%
    sum4, limit4 = calculate_rental_batch(50, 3.50, 0.20)
    print(f"Партия 4 (African Egg): Сумма {sum4}$. Превышение лимита: {limit4}")
