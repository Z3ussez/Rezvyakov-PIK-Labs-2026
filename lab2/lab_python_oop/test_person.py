
import unittest

from lab_python_oop.student import Student
from lab_python_oop.teacher import Teacher
from lab_python_oop.head_of_department import HeadOfDepartment


class TestPerson(unittest.TestCase):

    def test_student_income(self):
        student = Student("Иванов Иван Иванович", 20, "Мужской", 1, "ПИ-20")
        self.assertEqual(student.get_income(), 5050)

    def test_teacher_income(self):
        teacher = Teacher("Петров Петр Петрович", 45, "Мужской", 10, "Python")
        self.assertEqual(teacher.get_income(), 55000)

    def test_head_income(self):
        head = HeadOfDepartment(
            "Сидорова Анна Ивановна",
            50, "Женский", 20, "Python", "Информатики"
        )
        self.assertEqual(head.get_income(), 84000)

    def test_invalid_age(self):
        student = Student("Иванов Иван Иванович", 20, "Мужской", 1, "ПИ-20")
        with self.assertRaises(ValueError):
            student.age = 10

    def test_invalid_experience(self):
        teacher = Teacher("Петров Петр Петрович", 45, "Мужской", 10, "Python")
        with self.assertRaises(ValueError):
            teacher.experience = -1

    def test_student_group(self):
        student = Student("Иванов Иван Иванович", 20, "Мужской", 1, "ПИ-20")
        self.assertEqual(student.group, "ПИ-20")


if __name__ == "__main__":
    unittest.main()
