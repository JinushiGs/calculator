def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b

print("Калькулятор")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

print("Сумма:", add(a, b))
print("Разность:", subtract(a, b))
print("Произведение:", multiply(a, b))
print("Частное:", divide(a, b))
