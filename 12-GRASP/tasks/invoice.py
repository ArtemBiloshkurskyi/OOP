from dataclasses import dataclass
from numbers import Real


@dataclass(frozen=True)
class Invoice:
    """Рахунок: незмінний запис, що не вміє себе зберігати."""

    number: str
    amount: float

    def __post_init__(self):
        """Перевіряє номер і суму."""
        if not isinstance(self.number, str) or not self.number.strip():
            raise ValueError("Номер не може бути порожнім")
        if not isinstance(self.amount, Real) or self.amount < 0:
            raise ValueError("Сума має бути числом >= 0")


class InvoiceRepository:
    """GRASP Pure Fabrication: штучний клас, що відповідає за зберігання."""

    def __init__(self):
        """Створює порожній репозиторій."""
        self._invoices = {}

    def save(self, invoice):
        """Зберігає рахунок; той самий номер замінює старий запис."""
        if not isinstance(invoice, Invoice):
            raise TypeError("Очікується об'єкт Invoice")
        self._invoices[invoice.number] = invoice

    def find(self, number):
        """Повертає рахунок за номером або None."""
        return self._invoices.get(number)

    def total_amount(self):
        """Повертає сумарну суму всіх збережених рахунків."""
        return sum(invoice.amount for invoice in self._invoices.values())
