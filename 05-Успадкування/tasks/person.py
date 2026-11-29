MIN_AGE = 0
MAX_AGE = 150


def _clean_text(value, name):
    """Повертає текст без пробілів по краях або кидає ValueError."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} не може бути порожнім")
    return value.strip()


class Person:
    """Людина з прізвищем і віком."""

    def __init__(self, surname, age):
        if not isinstance(age, int) or not MIN_AGE <= age <= MAX_AGE:
            raise ValueError("Вік має бути цілим числом від 0 до 150")
        self.surname = _clean_text(surname, "Прізвище")
        self.age = age

    def info(self):
        """Повертає прізвище та вік."""
        return f"{self.surname}, {self.age} р."


class Student(Person):
    """Студент: людина з групою."""

    def __init__(self, surname, age, group):
        super().__init__(surname, age)
        self.group = _clean_text(group, "Група")

    def info(self):
        """Розширює інформацію батька групою."""
        return f"{super().info()}, група {self.group}"


class Teacher(Person):
    """Викладач: людина з кафедрою."""

    def __init__(self, surname, age, department):
        super().__init__(surname, age)
        self.department = _clean_text(department, "Кафедра")

    def info(self):
        """Розширює інформацію батька кафедрою."""
        return f"{super().info()}, кафедра {self.department}"


def get_students(people):
    """Повертає зі списку людей лише студентів (через isinstance)."""
    if not isinstance(people, (list, tuple)):
        raise ValueError("Очікується список людей")
    return [person for person in people if isinstance(person, Student)]
