# Исходная необработанная строка из источника данных
raw_user_record = " 10827 ; aLeXanDer_vLaDimiRov ; mInSk ; ACTIVE "

# 1. Разбиваем строку по точке с запятой
elements = raw_user_record.split(";")

# 2. Очищаем элементы от пробелов, нормализуем согласно правилам
uid = elements[0].strip()
name = elements[1].strip()
city = elements[2].strip()
status = elements[3].strip()

# 3-6. Применяем форматирование и регистры к каждому элементу
processed_uid = f"UID-{uid}"
processed_name = name.replace("_", " ").title()
processed_city = city.upper()
processed_status = status.lower()

# Собираем все обработанные элементы в новый список
processed_list = [processed_uid, processed_name, processed_city, processed_status]

# 7. Объединяем элементы через разделитель | и выводим результат
normalized_record = " | ".join(processed_list)
print(f"Нормализованная запись: {normalized_record}")
