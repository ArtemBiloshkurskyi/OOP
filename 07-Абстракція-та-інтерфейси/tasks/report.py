from abc import ABC, abstractmethod
from numbers import Real

DEFAULT_FOOTER = "--- кінець звіту ---"


class Report(ABC):
    """Шаблонний метод build(): шапка, рядки та підвал."""

    def __init__(self, data):
        """Зберігає дані звіту: словник «назва - число >= 0»."""
        if not isinstance(data, dict):
            raise ValueError("Дані мають бути словником")
        valid = all(isinstance(name, str) and isinstance(value, Real)
                    and value >= 0 for name, value in data.items())
        if not valid:
            raise ValueError("Очікується словник «назва - число >= 0»")
        self._data = dict(data)

    def build(self):
        """Збирає звіт: шапка, рядки, підвал (шаблонний метод)."""
        return "\n".join([self.header(), *self.rows(), self.footer()])

    @abstractmethod
    def header(self):
        """Повертає шапку звіту."""

    @abstractmethod
    def rows(self):
        """Повертає список рядків звіту."""

    def footer(self):
        """Повертає підвал; за замовчуванням однаковий для всіх звітів."""
        return DEFAULT_FOOTER


class SalesReport(Report):
    """Звіт про продажі: товар - сума, у підвалі підсумок."""

    def header(self):
        """Повертає шапку звіту про продажі."""
        return "Звіт про продажі"

    def rows(self):
        """Повертає рядки «товар: сума»."""
        return [f"{item}: {amount}" for item, amount in self._data.items()]

    def footer(self):
        """Повертає підвал із загальною сумою."""
        return f"Разом: {sum(self._data.values())}"


class InventoryReport(Report):
    """Звіт про склад: підвал за замовчуванням."""

    def header(self):
        """Повертає шапку звіту про склад."""
        return "Звіт про склад"

    def rows(self):
        """Повертає рядки «товар: кількість шт.»."""
        return [f"{item}: {qty} шт." for item, qty in self._data.items()]


def demo():
    """Показує два звіти з однаковим шаблоном і заборону Report()."""
    reports = [SalesReport({"Хліб": 120, "Молоко": 80}),
               InventoryReport({"Хліб": 10, "Молоко": 4})]
    for report in reports:
        print(report.build())
    try:
        Report({})
    except TypeError as error:
        print("Report() заборонено:", error)


if __name__ == "__main__":
    demo()
