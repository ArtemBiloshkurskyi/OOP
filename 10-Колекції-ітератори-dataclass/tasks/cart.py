from dataclasses import dataclass, field
from numbers import Real


@dataclass(frozen=True)
class Item:
    """Позиція кошика: назва, ціна та кількість."""

    name: str
    price: float
    qty: int

    def __post_init__(self):
        """Перевіряє назву, ціну та кількість."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(self.price, Real) or self.price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        if not isinstance(self.qty, int) or self.qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")


@dataclass
class Cart:
    """Кошик: список позицій створює default_factory, тому він не спільний."""

    items: list = field(default_factory=list)

    def add(self, name, price, qty):
        """Додає позицію до кошика."""
        self.items.append(Item(name, price, qty))

    def total(self):
        """Повертає загальну вартість кошика."""
        return sum(item.price * item.qty for item in self.items)
