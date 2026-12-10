
from lab_python_oop.person import Person


class Teacher(Person):
    def __init__(self, full_name, age, gender, experience, subject):
        super().__init__(full_name, age, gender, experience)
        self.__subject = subject

    @property
    def subject(self):
        return self.__subject

    @subject.setter
    def subject(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Предмет не может быть пустым")
        self.__subject = value

    def get_base_income(self):
        return 50000

    def __str__(self):
        return (
            "Преподаватель\n"
            + super().__str__()
            + f"\nПредмет: {self.subject}"
        )
