
from colorama import Fore, Style, init

from lab_python_oop.student import Student
from lab_python_oop.teacher import Teacher
from lab_python_oop.head_of_department import HeadOfDepartment

init(autoreset=True)


def main():
    # Демонстрация библиотеки Colorama
    print(Fore.GREEN + "====================================")
    print(Fore.GREEN + "     ЛАБОРАТОРНАЯ РАБОТА №2")
    print(Fore.GREEN + "====================================")

    print(Fore.CYAN + "\nДемонстрация библиотеки Colorama:")
    print(Fore.RED + "Этот текст красный")
    print(Fore.GREEN + "Этот текст зелёный")
    print(Fore.BLUE + "Этот текст синий")
    print(Fore.YELLOW + "Этот текст жёлтый")

    print(Fore.WHITE + "\nВыберите тип объекта:")
    print(Fore.YELLOW + "1. Студент")
    print(Fore.YELLOW + "2. Преподаватель")
    print(Fore.YELLOW + "3. Заведующий кафедрой")
    print(Fore.RED + "0. Выход")

    choice = input(Fore.CYAN + "\nВаш выбор: ")

    if choice == "1":
        print(Fore.GREEN + "Выбран студент")
    elif choice == "2":
        print(Fore.GREEN + "Выбран преподаватель")
    elif choice == "3":
        print(Fore.GREEN + "Выбран заведующий кафедрой")
    elif choice == "0":
        print(Fore.RED + "Выход из программы")
    else:
        print(Fore.RED + "Неверный выбор")


if __name__ == "__main__":
    main()
