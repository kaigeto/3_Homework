from typing import List, Union

def multiply_list(elements: List[Union[int, float]], multiplier: Union[int, float] = 2) -> List[Union[int, float]]:
    return [element * multiplier for element in elements]

def main():
    try:
        input_str = input("Введите список чисел через пробел: ")
        elements: List[Union[int, float]] = []
        for x in input_str.split():
            if '.' in x:
                elements.append(float(x))
            else:
                elements.append(int(x))

        multiplier_input = input("Введите множитель (по умолчанию 2): ")

        if multiplier_input.strip():
            if '.' in multiplier_input:
                multiplier: Union[int, float] = float(multiplier_input)
            else:
                multiplier = int(multiplier_input)
        else:
            multiplier = 2

        result_function = multiply_list(elements, multiplier)
        result_lambda = list(map(lambda x: x * multiplier, elements))

        def format_output(value: Union[int, float]) -> Union[int, float]:
            if isinstance(value, float) and value.is_integer():
                return int(value)
            return value

        formatted_function = [format_output(x) for x in result_function]
        formatted_lambda = [format_output(x) for x in result_lambda]

        print(f"Результат (функция): {formatted_function}")
        print(f"Результат (лямбда-функция): {formatted_lambda}")

    except ValueError:
        print("Ошибка: Некорректный ввод!")

if __name__ == "__main__":
    main()