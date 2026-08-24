import random

# Задание 1: Приветствие
name = input("Как тебя зовут?\n")
print(f"Привет, {name}! Приятно познакомиться\n")

# Задание 2: Площадь прямоугольника
length = int(input("Введите длину прямоугольника: "))
width = int(input("Введите ширину прямоугольника: "))
area = length * width
print(f"Площадь прямоугольника: {area}\n")

# Задание 3: Конвертер температур
celsius = float(input("Введите температуру в градусах Цельсия: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{int(celsius)}°C это {fahrenheit:.1f}°F\n")

# Задание 4: Проверка числа на чётность
number = int(input("Введите целое число: "))
if number % 2 == 0:
    print(f"Число {number} – чётное.\n")
else:
    print(f"Число {number} – нечётное.\n")

# Задание 5: Игра «Угадай число»
secret_number = random.randint(1, 20)
attempts = 5
print("Я загадал число от 1 до 20. У тебя 5 попыток!")

while attempts > 0:
    current_attempt = 6 - attempts
    guess = int(input(f"Попытка {current_attempt}. Введите число: "))

    if guess == secret_number:
        print("Ты угадал! Отличная работа.\n")
        break
    elif guess < secret_number:
        print("Слишком мало!", end=" ")
    else:
        print("Слишком много!", end=" ")

    attempts -= 1
    if attempts > 0:
        print(f"Осталось попыток: {attempts}\n")
    else:
        print(f"\nПопытки закончились. Я загадал число {secret_number}.\n")

# Задание 6: Калькулятор
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
operator = input("Выберите оператор (+, -, *, /): ")

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Ошибка: деление на ноль!"
else:
    result = "Ошибка: неверный оператор!"

if isinstance(result, float):
    print(f"Результат: {num1} {operator} {num2} = {result}")
else:
    print(result)
