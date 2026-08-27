# Список транзакций, полученных от платежного шлюза
raw_transactions = ["SUCCESS:100", "FAILED:50", "SUCCESS:-10", "SUCCESS:0", "SUCCESS:250", "ERROR:200"]

# Реализация фильтрации в одну строку с помощью List Comprehension
# 1. Отсеиваем не SUCCESS. 2-3. Разбиваем строку и отсекаем суммы <= 0. 4. Преобразуем в int.
clean_transactions = [
    int(tx.split(":")[1])
    for tx in raw_transactions
    if tx.startswith("SUCCESS:") and int(tx.split(":")[1]) > 0
]

# Выводим ожидаемый результат
print(f"Очищенные транзакции: {clean_transactions}")
