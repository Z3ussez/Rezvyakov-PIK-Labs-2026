
from lab_python_oop.teacher import Teacher


class HeadOfDepartment(Teacher):
    def __init__(
        self, full_name, age, gender, experience,
        subject, department
    ):
        super().__init__(
            full_name, age, gender, experience, subject
        )
        self.__department = department

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название кафедры не может быть пустым")
        self.__department = value

    def get_base_income(self):
        return 70000

    def __str__(self):
        return (
            "Заведующий кафедрой\n"
            + super().__str__()
            + f"\nКафедра: {self.department}"
        )
