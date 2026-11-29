from numbers import Real

ALLOWANCE_PER_LEVEL = 500
MIN_LEVEL = 1


def _ensure_non_negative(value, name):
    """Перевіряє, що value є невід'ємним числом."""
    if not isinstance(value, Real) or value < 0:
        raise ValueError(f"{name} має бути числом >= 0")


class Employee:
    """Працівник з іменем і ставкою."""

    def __init__(self, name, rate):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        _ensure_non_negative(rate, "Ставка")
        self.name = name.strip()
        self.rate = rate

    def pay(self):
        """Повертає виплату працівнику (лише ставка)."""
        return self.rate


class Manager(Employee):
    """Менеджер: до ставки додається бонус."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)
        _ensure_non_negative(bonus, "Бонус")
        self.bonus = bonus

    def pay(self):
        """Повертає ставку плюс бонус."""
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: до ставки додається надбавка за рівень."""

    def __init__(self, name, rate, level):
        super().__init__(name, rate)
        if not isinstance(level, int) or level < MIN_LEVEL:
            raise ValueError("Рівень має бути цілим числом >= 1")
        self.level = level

    def pay(self):
        """Повертає ставку плюс надбавку за рівень."""
        return super().pay() + self.level * ALLOWANCE_PER_LEVEL


def total_payroll(employees):
    """Повертає загальну суму виплат усім працівникам зі списку."""
    if not isinstance(employees, (list, tuple)):
        raise ValueError("Очікується список працівників")
    if not all(isinstance(person, Employee) for person in employees):
        raise ValueError("Список має містити лише працівників")
    return sum(person.pay() for person in employees)
