# Поток данных телеметрии от серверов кластера
system_telemetry = [
    ("srv_01", 12.5, 64, "online"),
    ("srv_02", 85.0, 92, "online"),
    ("srv_03", 0.0, 0, "offline"),
    ("srv_04", 45.2, 78, "online"),
    ("srv_05", 95.1, 99, "online")
]

# 1-3. Агрегация через генераторы списков с распаковкой кортежей (без индексов и ручных счетчиков)
active_nodes = [name for name, cpu, ram, status in system_telemetry if status == "online"]
cpu_loads = [cpu for name, cpu, ram, status in system_telemetry if status == "online"]
ram_usages = [ram for name, cpu, ram, status in system_telemetry if status == "online"]

# 4. Рассчитываем итоговые метрики встроенными функциями
active_count = len(active_nodes)
avg_cpu = round(sum(cpu_loads) / active_count, 2)
max_ram = max(ram_usages)

# 5. Формируем итоговый вложенный словарь отчета
telemetry_report = {
    'active_nodes_count': active_count,
    'metrics': {
        'average_cpu': avg_cpu,
        'max_ram': max_ram
    }
}

# Вывод результатов в консоль
print(f"Активные узлы в сети: {active_nodes}")
print("Итоговый отчет телеметрии:")
print("{")
print(f"  'active_nodes_count': {telemetry_report['active_nodes_count']},")
print("  'metrics': {")
print(f"    'average_cpu': {telemetry_report['metrics']['average_cpu']},")
print(f"    'max_ram': {telemetry_report['metrics']['max_ram']}")
print("  }")
print("}")
