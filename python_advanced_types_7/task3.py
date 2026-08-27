# Конфигурационный словарь, полученный от сервиса инициализации
db_config = {
    "connection": {
        "host": "production-db.internal",
        "port": 5432,
        "user": "postgres"
    }
}

# 1. Безопасно извлекаем host и port с помощью метода .get()
connection_dict = db_config.get("connection", {})
host = connection_dict.get("host")
port = connection_dict.get("port")

# 2. Безопасно проверяем ssl_settings и ssl_mode без блоков try-except
ssl_mode = db_config.get("ssl_settings", {}).get("ssl_mode", "verify-full")

# 3. Изменяем значение пользователя на admin
connection_dict["user"] = "admin"

# 4. Добавляем новый параметр max_connections
connection_dict["max_connections"] = 100

# 5. Выводим итоговую конфигурацию на экран
print(f"SSL Mode: {ssl_mode}")
print("Параметры соединения:")
for key, value in connection_dict.items():
    print(f"* {key}: {value}")
