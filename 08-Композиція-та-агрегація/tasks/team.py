from numbers import Real


class Employee:
    """Працівник живе незалежно від команд (агрегація «багато до багатьох»)."""

    def __init__(self, name, salary):
        """Створює працівника; зарплата має бути числом >= 0."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if not isinstance(salary, Real) or salary < 0:
            raise ValueError("Зарплата має бути числом >= 0")
        self._name = name.strip()
        self._salary = salary
        self._teams = []

    @property
    def salary(self):
        """Повертає зарплату (лише читання)."""
        return self._salary

    @property
    def teams(self):
        """Повертає кортеж команд працівника (лише для читання)."""
        return tuple(self._teams)

    def _attach(self, team):
        """Запам'ятовує команду; викликається лише з Team.add_member."""
        self._teams.append(team)

    def _detach(self, team):
        """Забуває команду; викликається лише з Team.remove_member."""
        self._teams.remove(team)


class Team:
    """Агрегація: команда містить працівників, але не створює їх."""

    def __init__(self, name):
        """Створює порожню команду."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = name.strip()
        self._members = []

    @property
    def members(self):
        """Повертає кортеж учасників (лише для читання)."""
        return tuple(self._members)

    def add_member(self, employee):
        """Додає працівника й оновлює обидва боки зв'язку."""
        if not isinstance(employee, Employee):
            raise TypeError("Очікується об'єкт Employee")
        if employee in self._members:
            raise ValueError("Працівник уже в команді")
        self._members.append(employee)
        employee._attach(self)

    def remove_member(self, employee):
        """Видаляє працівника й оновлює обидва боки зв'язку."""
        if employee not in self._members:
            raise ValueError("Працівника немає в команді")
        self._members.remove(employee)
        employee._detach(self)

    def total_salary(self):
        """Повертає сумарну зарплату учасників."""
        return sum(member.salary for member in self._members)
