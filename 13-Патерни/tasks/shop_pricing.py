from abc import ABC, abstractmethod

PERCENT = 100
GIFT_WRAP_FEE = 20


class Discount(ABC):
    """Абстракція знижки (Strategy)."""

    @abstractmethod
    def apply(self, amount):
        """Повертає суму після знижки."""


class NoDiscount(Discount):
    """Strategy: без знижки."""

    def apply(self, amount):
        """Повертає суму без змін."""
        return amount


class PercentDiscount(Discount):
    """Strategy: знижка у відсотках."""

    def __init__(self, percent):
        """Створює знижку від 0 до 100 відсотків."""
        if not 0 <= percent <= PERCENT:
            raise ValueError("Знижка має бути від 0 до 100")
        self._percent = percent

    def apply(self, amount):
        """Повертає суму мінус відсоток."""
        return amount * (PERCENT - self._percent) / PERCENT


class GiftWrap(Discount):
    """Decorator: додає плату за пакування до результату іншої знижки."""

    def __init__(self, inner):
        """Приймає знижку, яку обгортає."""
        if not isinstance(inner, Discount):
            raise TypeError("Очікується об'єкт Discount")
        self._inner = inner

    def apply(self, amount):
        """Рахує знижку й додає плату за пакування."""
        return self._inner.apply(amount) + GIFT_WRAP_FEE
