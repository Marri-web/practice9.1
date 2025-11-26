import csv
import os

INPUT_FILE = "lab9.csv"
OUTPUT_FILE = "new_lab9.csv"
COUNTRY_INDEX = 2

VALUE_INDEX = 4


def process_csv_data():
    data = []

    try:

        with open(INPUT_FILE, 'r', encoding='utf-8') as infile:
            reader = csv.reader(infile)

            next(reader)
            next(reader)
            next(reader)
            next(reader)

            header = next(reader)

            print(f"## Вміст файлу: {INPUT_FILE} ##")
            print(f"{header[COUNTRY_INDEX]:<30}: {header[VALUE_INDEX]}")
            print("-" * 45)

            for row in reader:
                if len(row) > VALUE_INDEX and row[VALUE_INDEX].strip():
                    data.append(row)
                    print(f"{row[COUNTRY_INDEX]:<30}: {row[VALUE_INDEX]}")

    except FileNotFoundError:
        print(f"\nПомилка: Файл {INPUT_FILE} не знайдено!")
        return
    except IndexError:
        print(
            f"\nПомилка: Неправильні індекси стовпців.")
        return

    print("\n" + "=" * 50)

    while True:
        indicator_str = input("Введіть мінімальне значення ВВП (число): ")
        try:
            indicator_val = float(indicator_str.replace(',', '.'))
            break
        except ValueError:
            print("Некоректний ввід.")

    os.system('cls' if os.name == 'nt' else 'clear')

    # Пошук та запис результату
    found_data = []

    for row in data:
        try:
            if float(row[VALUE_INDEX]) > indicator_val:
                found_data.append([row[COUNTRY_INDEX], float(row[VALUE_INDEX])])
        except ValueError:
            pass

    try:
        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as outfile:
            writer = csv.writer(outfile)
            writer.writerow([header[COUNTRY_INDEX], header[VALUE_INDEX]])
            writer.writerows(found_data)

        print(f"## Результати пошуку: ВВП > {indicator_val} ##")
        print("-" * 45)

        if found_data:
            for country, value in found_data:
                print(f"{country:<30}: {value}")
            print("-" * 45)
            print(f"Результати ({len(found_data)} країн) записано у файл: **{OUTPUT_FILE}**")
        else:
            print(f"Не знайдено країн з ВВП, більшим за {indicator_val}.")

    except Exception as e:
        print(f"\nПомилка під час запису файлу.")


if __name__ == "__main__":
    process_csv_data()