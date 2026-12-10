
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

    people = []
    while True:
        print(Fore.WHITE + "\nВыберите тип объекта:")
        print(Fore.YELLOW + "1. Студент")
        print(Fore.YELLOW + "2. Преподаватель")
        print(Fore.YELLOW + "3. Заведующий кафедрой")
        print(Fore.RED + "0. Вывести список и выйти")

        choice = input(Fore.CYAN + "\nВаш выбор: ").strip()

        if choice == "1":
            person = Student("Иванов Иван Иванович", 20, "Мужской", 1, "ПИ-20")
        elif choice == "2":
            person = Teacher("Петров Петр Петрович", 45, "Мужской", 10, "Python")
        elif choice == "3":
            person = HeadOfDepartment(
                "Сидорова Анна Ивановна", 50, "Женский", 20, "Python", "Информатики"
            )
        elif choice == "0":
            break
        else:
            print(Fore.RED + "Неверный выбор")
            continue

        people.append(person)
        print(Fore.GREEN + f"Добавлен объект: {person.full_name}")

    print(Fore.CYAN + "\nСписок созданных объектов")
    if not people:
        print("Список пуст.")
    for person in people:
        print()
        print(person)


if __name__ == "__main__":
    main()
