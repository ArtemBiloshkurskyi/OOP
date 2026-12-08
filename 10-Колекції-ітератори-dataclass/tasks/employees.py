from collections import defaultdict
from dataclasses import dataclass
from heapq import nlargest
from numbers import Real


@dataclass(frozen=True)
class Employee:
    """Працівник: ім'я, відділ і зарплата (незмінний запис)."""

    name: str
    dept: str
    salary: float

    def __post_init__(self):
        """Перевіряє ім'я, відділ і зарплату."""
        if not self.name or not self.dept:
            raise ValueError("Ім'я та відділ не можуть бути порожніми")
        if not isinstance(self.salary, Real) or self.salary < 0:
            raise ValueError("Зарплата має бути числом >= 0")


def sort_employees(items):
    """Сортує за відділом, а в межах відділу за зарплатою за спаданням."""
    return sorted(items, key=lambda emp: (emp.dept, -emp.salary))


def group_by(items, key):
    """Групує елементи у словник «значення ключа - список елементів»."""
    if not callable(key):
        raise ValueError("key має бути функцією")
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def top_n(items, n):
    """Повертає n працівників із найбільшою зарплатою."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n має бути цілим числом >= 0")
    return nlargest(n, items, key=lambda emp: emp.salary)


def dept_totals(items):
    """Повертає сумарну зарплату за відділами."""
    totals = defaultdict(int)
    for emp in items:
        totals[emp.dept] += emp.salary
    return dict(totals)
