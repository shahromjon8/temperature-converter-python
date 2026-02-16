def convert_temperature(value, from_unit, to_unit):
    # Переводим сначала в Цельсий
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        return None

    # Перевод из Цельсия в нужную единицу
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius * 9 / 5 + 32
    elif to_unit == "K":
        return celsius + 273.15
    else:
        return None


def get_full_name(unit):
    names = {
        "C": "Цельсий (°C)",
        "F": "Фаренгейт (°F)",
        "K": "Кельвин (K)",
    }
    return names.get(unit, unit)


def console_mode():
    try:
        print("\nВведите значение температуры:")
        value = float(input(">>> "))

        print("\nИз какой единицы?")
        print(" C - Цельсий (°C)")
        print(" F - Фаренгейт (°F)")
        print(" K - Кельвин (K)")
        from_unit = input("Введите букву: ").upper()

        print("\nВ какую единицу перевести?")
        print(" C - Цельсий (°C)")
        print(" F - Фаренгейт (°F)")
        print(" K - Кельвин (K)")
        to_unit = input("Введите букву: ").upper()

        result = convert_temperature(value, from_unit, to_unit)

        if result is not None:
            print("\n---------------------------")
            print(f"Ввод: {value} {get_full_name(from_unit)}")
            print(f"Перевод на {get_full_name(to_unit)}")
            print(f"Результат: {result:.2f} {get_full_name(to_unit)}")
            print("---------------------------")
        else:
            print("Ошибка ввода единиц измерения!")

    except ValueError:
        print("Ошибка: введите корректное числовое значение!")


def file_mode():
    try:
        with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
            for line in infile:
                line = line.strip()
                if not line:
                    continue

                parts = line.split()
                if len(parts) != 3:
                    print("Ошибка формата строки в файле!")
                    outfile.write("Ошибка формата строки\n")
                    continue

                value_str, from_unit, to_unit = parts

                try:
                    value = float(value_str)
                except ValueError:
                    print("Ошибка: некорректное число!")
                    outfile.write("Ошибка: некорректное число\n")
                    continue

                from_unit = from_unit.upper()
                to_unit = to_unit.upper()

                result = convert_temperature(value, from_unit, to_unit)

                if result is not None:
                    print("\n---------------------------")
                    print(f"Ввод из файла: {value} {get_full_name(from_unit)}")
                    print(f"Перевод на {get_full_name(to_unit)}")
                    print(f"Результат: {result:.2f} {get_full_name(to_unit)}")
                    print("---------------------------")

                    outfile.write(
                        f"Ввод из файла: {value} {get_full_name(from_unit)}\n"
                    )
                    outfile.write(f"Перевод на {get_full_name(to_unit)}\n")
                    outfile.write(
                        f"Результат: {result:.2f} {get_full_name(to_unit)}\n\n"
                    )
                else:
                    print("Ошибка единиц измерения!")
                    outfile.write("Ошибка единиц измерения\n")

        print("\nОбработка файла завершена.")
        print("Результаты записаны в output.txt")

    except FileNotFoundError:
        print("Ошибка: файл input.txt не найден!")


def main():
    while True:
        print("\n=== Перевод температуры ===")
        print("Режимы ввода:")
        print(" 1 - Ввод через консоль")
        print(" 2 - Ввод из файла")
        print(" 0 - Выход")

        choice = input("Выберите режим: ")

        if choice == "1":
            console_mode()
        elif choice == "2":
            file_mode()
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()
