from abc import ABC, abstractmethod

INSERT_SQL = "INSERT INTO salaries (name, salary) VALUES (%s, %s)"


class SalaryRepository(ABC):
    """Абстракція сховища зарплат."""

    @abstractmethod
    def save(self, name, salary):
        """Зберігає зарплату працівника."""


class SqlSalaryRepository(SalaryRepository):
    """Зберігає зарплати в БД через з'єднання."""

    def __init__(self, connection):
        """Приймає готове з'єднання."""
        self._connection = connection

    def save(self, name, salary):
        """Виконує INSERT."""
        self._connection.execute(INSERT_SQL, (name, salary))


class PayslipFormatter:
    """Формує текст розрахункового листа."""

    def format(self, employee, salary):
        """Повертає рядок листа."""
        return (f"Розрахунковий лист: {employee.name} "
                f"({employee.position}) - {salary}")
