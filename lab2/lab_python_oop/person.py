
class Person:
    def __init__(self, full_name, age, gender, experience):
        self.__full_name = full_name
        self.__age = age
        self.__gender = gender
        self.__experience = experience

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ФИО не может быть пустым")
        self.__full_name = value

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or not 16 <= value <= 100:
            raise ValueError("Некорректный возраст")
        self.__age = value

    @property
    def gender(self):
        return self.__gender

    @gender.setter
    def gender(self, value):
        if value not in ("Мужской", "Женский"):
            raise ValueError("Некорректный пол")
        self.__gender = value

    @property
    def experience(self):
        return self.__experience

    @experience.setter
    def experience(self, value):
        if not isinstance(value, int) or not 0 <= value <= 60:
            raise ValueError("Некорректный стаж")
        self.__experience = value

    def get_base_income(self):
        return 0

    def get_income(self):
        bonus = min(self.experience * 0.01, 0.30)
        return round(self.get_base_income() * (1 + bonus), 2)

    def __str__(self):
        return (
            f"ФИО: {self.full_name}\n"
            f"Возраст: {self.age}\n"
            f"Пол: {self.gender}\n"
            f"Стаж: {self.experience} лет\n"
            f"Доход: {self.get_income():.2f} руб."
        )
