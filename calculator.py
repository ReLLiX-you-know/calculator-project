<<<<<<< HEAD
# calculator.py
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

def main():
    print("Простой калькулятор")
    print("Доступные операции: +, -, *, /")
    
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    op = input("Введите операцию (+, -, *, /): ")
    
    if op == '+':
        result = add(a, b)
    elif op == '-':
        result = subtract(a, b)
    elif op == '*':
        result = multiply(a, b)
    elif op == '/':
        result = divide(a, b)
    else:
        result = "Неизвестная операция"
    
    print(f"Результат: {result}")

if __name__ == "__main__":
    main()
=======

def sqrt(a):
    if a < 0:
        return "Ошибка: квадратный корень из отрицательного числа"
    return a ** 0.5

# Добавьте в функцию main():
# После остальных операций добавьте:
#     elif op == 'sqrt':
#         result = sqrt(a)
>>>>>>> 57391edf5fc6275d13122fc259e815faf3c96d77
