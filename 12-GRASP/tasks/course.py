class Enrollment:
    """Запис студента на курс; його створює лише Course (принцип Creator)."""

    def __init__(self, student):
        """Створює запис для студента."""
        self._student = student

    @property
    def student(self):
        """Повертає студента запису (потрібно курсу для списку студентів)."""
        return self._student


class Course:
    """GRASP Creator: курс записує студентів, тож сам створює Enrollment."""

    def __init__(self, title, capacity):
        """Створює курс; місткість має бути додатним цілим числом."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Місткість має бути додатним цілим числом")
        self._title = title.strip()
        self._capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записує студента; дублікат або переповнення кидають ValueError."""
        if any(item.student == student for item in self._enrollments):
            raise ValueError("Студент уже записаний")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("Курс переповнений")
        self._enrollments.append(Enrollment(student))

    def students(self):
        """Повертає кортеж записаних студентів (лише для читання)."""
        return tuple(item.student for item in self._enrollments)
