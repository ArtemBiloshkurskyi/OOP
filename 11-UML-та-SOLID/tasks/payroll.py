from abc import ABC, abstractmethod
from dataclasses import dataclass

PERCENT = 100
DEVELOPER_PERCENT = 110
MANAGER_PERCENT = 150
INTERN_PERCENT = 50


@dataclass(frozen=True)
class Employee:
    """Дані працівника: ім'я, посада й ставка."""

    name: str
    position: str
    base_salary: float


class SalaryRule(ABC):
    """Стратегія розрахунку зарплати."""

    @abstractmethod
    def calculate(self, base_salary):
        """Повертає зарплату від ставки."""


class PercentRule(SalaryRule):
    """Зарплата як відсоток від ставки."""

    def __init__(self, percent):
        """Запам'ятовує відсоток."""
        self._percent = percent

    def calculate(self, base_salary):
        """Повертає зарплату."""
        return base_salary * self._percent / PERCENT


def default_rules():
    """Повертає новий словник правил за посадою."""
    return {
        "developer": PercentRule(DEVELOPER_PERCENT),
        "manager": PercentRule(MANAGER_PERCENT),
        "intern": PercentRule(INTERN_PERCENT),
    }


class Payroll:
    """Оркеструє розрахунок, збереження й розрахунковий лист."""

    def __init__(self, rules, repository, formatter):
        """Створює сервіс із готових залежностей."""
        self._rules = dict(rules)
        self._repository = repository
        self._formatter = formatter

    def run(self, employee):
        """Рахує, зберігає й повертає текст розрахункового листа."""
        if employee.position not in self._rules:
            raise ValueError(f"Невідома посада: {employee.position!r}")
        rule = self._rules[employee.position]
        salary = rule.calculate(employee.base_salary)
        self._repository.save(employee.name, salary)
        return self._formatter.format(employee, salary)
