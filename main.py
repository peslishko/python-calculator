def show_menu():
    print("\nМеню:")
    print("1 - Сложение чисел")
    print("2 — вычитание")
    print("3 — умножение")
    print("4 — деление")
    print("5 — среднее списка")
    print("6 — выход")
    print("7 — помощь")


def read_float(prompt):
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if not raw:
            print("Ошибка! Вы ничего не ввели.")
            continue
        try:
            return float(raw)
        except ValueError:
            print("Ошибка: введите корректное число (например, 3.14).")


def read_number_list(prompt):
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Ошибка: список не может быть пустым. Введите числа через пробел.")
            continue

        numbers = []
        has_error = False

        for token in raw.split():
            try:
                numbers.append(float(token.replace(",", ".")))
            except ValueError:
                print(f"Ошибка: '{token}' не является числом. "
                      "Введите список чисел через пробел.")
                has_error = True
                break

        if not has_error:
            return numbers


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("деление на ноль невозможно")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("нельзя вычислить среднее пустого списка")
    return sum(numbers) / len(numbers)


def main():
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "6":
            print("Выход из программы.")
            return

        if choice in {"1", "2", "3", "4"}:
            a = read_float("Введите первое число: ")
            b = read_float("Введите второе число: ")

            try:
                if choice == "1":
                    result = add(a, b)
                elif choice == "2":
                    result = subtract(a, b)
                elif choice == "3":
                    result = multiply(a, b)
                else:
                    result = divide(a, b)

                print(f"Результат: {result:g}")

            except ZeroDivisionError as exc:
                print(f"Ошибка: {exc}.")

        elif choice == "5":
            numbers = read_number_list("Введите числа через пробел: ")

            try:
                result = average(numbers)
                print(f"Среднее: {result:g}")
            except ValueError as exc:
                print(f"Ошибка: {exc}.")

        else:
            print("Ошибка: неверный пункт меню. Выберите 1–6.")


if __name__ == "__main__":
    main()
    elif choice == "6":
    print("Этот калькулятор умеет складывать, вычитать, умножать и делить числа.")
