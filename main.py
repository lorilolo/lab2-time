import re


# Регулярное выражение для проверки времени
pattern = r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"


# Проверка введенного времени
def check_time(time):
    if re.fullmatch(pattern, time):
        return True
    else:
        return False


# Поиск времени в тексте
def find_time(text):
    search_pattern = r"(?<![0-9:])" + pattern + r"(?![0-9:])"

    result = re.findall(search_pattern, text)

    return result


# Вывод найденного времени
def show_result(result):
    if len(result) == 0:
        print("Корректное время не обнаружено")
    else:
        print("Найденное время:")

        for time in result:
            print(time)

        print("Количество совпадений:", len(result))


# Поиск времени в файле
def find_in_file():
    file_name = input("Введите название файла (или путь к нему): ")

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read()

        result = find_time(text)

        show_result(result)

    except FileNotFoundError:
        print("Ошибка: файл не найден")

    except UnicodeDecodeError:
        print("Ошибка: файл в неправильной кодирорвке")

    except OSError:
        print("Ошибка при открытии файла")


# Основное меню программы
def main():
    while True:
        print("\n----- ПРОВЕРКА ВРЕМЕНИ -----")
        print("1. Проверить введенное время")
        print("2. Найти время в тексте")
        print("3. Найти время в файле")
        print("0. Выйти")

        choice = input("Выберите действие: ")

        if choice == "1":
            time = input("Введите время в формате ЧЧ:ММ:СС: ")

            if check_time(time):
                print("Время указано правильно")
            else:
                print("Время указано неправильно")

        elif choice == "2":
            text = input("Введите текст: ")

            result = find_time(text)

            show_result(result)

        elif choice == "3":
            find_in_file()

        elif choice == "0":
            print("Программа завершена")
            break

        else:
            print("Такого пункта меню нет")


if __name__ == "__main__":
    main()