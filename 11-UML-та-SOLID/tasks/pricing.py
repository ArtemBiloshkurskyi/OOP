from abc import ABC, abstractmethod

PERCENT = 100
VIP_PERCENT_OFF = 20
STUDENT_PERCENT_OFF = 10


class Discount(ABC):
    """Стратегія знижки."""

    @abstractmethod
    def apply(self, amount):
        """Повертає суму після знижки."""


class PercentDiscount(Discount):
    """Знижка у відсотках; відсоток задає нащадок."""

    PERCENT_OFF = 0

    def apply(self, amount):
        """Повертає суму мінус PERCENT_OFF відсотків."""
        return amount * (PERCENT - self.PERCENT_OFF) / PERCENT


class RegularDiscount(PercentDiscount):
    """Звичайний клієнт: без знижки."""


class VipDiscount(PercentDiscount):
    """VIP-клієнт."""

    PERCENT_OFF = VIP_PERCENT_OFF


class StudentDiscount(PercentDiscount):
    """Студент."""

    PERCENT_OFF = STUDENT_PERCENT_OFF


def default_discounts():
    """Повертає новий словник знижок за типом клієнта."""
    return {
        "regular": RegularDiscount(),
        "vip": VipDiscount(),
        "student": StudentDiscount(),
    }


class PriceCalculator:
    """Рахує ціну за стратегією; нові типи додаються без змін класу."""

    def __init__(self, discounts):
        """Створює калькулятор зі словником «тип -> знижка»."""
        self._discounts = dict(discounts)

    def price(self, kind, amount):
        """Повертає ціну для типу клієнта."""
        if amount < 0:
            raise ValueError("Сума не може бути від'ємною")
        if kind not in self._discounts:
            raise ValueError(f"Невідомий тип клієнта: {kind!r}")
        return self._discounts[kind].apply(amount)
