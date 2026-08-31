# Список ролей с повторами
requested_roles = ["guest", "developer", "guest", "admin", "developer", "guest"]

# Набор обязательных административных ролей
required_admin_roles = {"admin", "security_officer", "audit_manager"}

# 1. Удаляем дубликаты путем преобразования во множество
unique_requested = set(requested_roles)

# 2. Пересечение множеств (роли присутствуют и там, и там)
common_admin_roles = unique_requested.intersection(required_admin_roles)

# 3. Разность множеств (недостающие роли)
missing_admin_roles = required_admin_roles.difference(unique_requested)

# 4. Проверка наличия роли через быстрый оператор in (за O(1))
has_security_officer = "security_officer" in unique_requested

# Вывод результатов работы модуля безопасности
print(f"Уникальные запрошенные роли: {unique_requested}")
print(f"Общие административные роли: {common_admin_roles}")
print(f"Недостающие административные роли: {missing_admin_roles}")
print(f"Наличие роли security_officer в запросе: {has_security_officer}")
