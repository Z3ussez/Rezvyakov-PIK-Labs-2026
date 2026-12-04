
from lab_python_oop.person import Person


class Student(Person):
    def __init__(self, full_name, age, gender, experience, group):
        super().__init__(full_name, age, gender, experience)
        self.__group = group

    @property
    def group(self):
        return self.__group

    @group.setter
    def group(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Группа не может быть пустой")
        self.__group = value

    def get_base_income(self):
        return 5000

    def __str__(self):
        return (
            "Студент\n"
            + super().__str__()
            + f"\nГруппа: {self.group}"
        )
