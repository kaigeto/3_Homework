import math
from typing import Union, List

def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    return a + b

def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    return a - b

def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    return a * b

def division(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно!")
    return a / b

def integer_division(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Аргументы должны быть целыми числами")
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно!")
    return a // b

def remainder_divison(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Аргументы должны быть целыми числами")
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно!")
    return a % b

def exponentiation(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    return a ** b

def factorial(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("Аргумент должен быть целым числом")
    if n < 0:
        raise ValueError("Факториал отрицательного числа не определен")
    return math.factorial(n)

def square_root(a: Union[int, float]) -> float:
    if not isinstance(a, (int, float)):
        raise TypeError("Аргумент должен быть числом")
    if a < 0:
        raise ValueError("Квадратный корень из отрицательного числа не определен в действительных числах")
    return math.sqrt(a)

def median(numbers: List[Union[int, float]]) -> float:
    if not numbers:
        raise ValueError("Список не может быть пустым")
    if not all(isinstance(x, (int, float)) for x in numbers):
        raise TypeError("Все элементы должны быть числами")

    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    else:
        return sorted_nums[mid]

def calculator():
    operations = {
        '1': ('Сложение', add, 2),
        '2': ('Вычитание', subtract, 2),
        '3': ('Умножение', multiply, 2),
        '4': ('Деление', division, 2),
        '5': ('Целочисленное деление', integer_division, 2),
        '6': ('Остаток от деления', remainder_divison, 2),
        '7': ('Возведение в степень', exponentiation, 2),
        '8': ('Факториал', factorial, 1),
        '9': ('Квадратный корень', square_root, 1),
        '10': ('Медиана', median, 'list')
    }

    print("Доступные операции:")
    for key, (name, _, _) in operations.items():
        print(f"{key}. {name}")
    print("-" * 20)

    while True:
        try:
            choice = input("Операция (или 'exit' для выхода): ").strip()

            if choice.lower() == 'exit':
                print("Программа завершена")
                break

            if choice not in operations:
                print("Неверный номер операции!")
                continue

            operation_name, operation_func, num_args = operations[choice]

            if num_args == 'list':
                nums_input = input("Список чисел через пробел: ")
                nums = [float(x) if '.' in x else int(x) for x in nums_input.split()]
                result = operation_func(nums)
                print(f">>> {result}")

            elif num_args == 1:
                a_input = input("Введите число: ")
                a = float(a_input) if '.' in a_input else int(a_input)
                result = operation_func(a)
                print(f">>> {result}")

            else:  # num_args == 2
                a_input = input("1 Слогаемое: ")
                b_input = input("2 Слогаемое: ")
                a = float(a_input) if '.' in a_input else int(a_input)
                b = float(b_input) if '.' in b_input else int(b_input)
                result = operation_func(a, b)
                print(f">>> {result}")

        except (ValueError, TypeError, ZeroDivisionError, ValueError) as e:
            print(f"Ошибка: {e}")
        except KeyboardInterrupt:
            print("Программа завершена")
            break

if __name__ == "__main__":
    calculator()