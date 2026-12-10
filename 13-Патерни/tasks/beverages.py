from abc import ABC, abstractmethod

ESPRESSO_PRICE = 50
TEA_PRICE = 30
MILK_PRICE = 10
SUGAR_PRICE = 5
CARAMEL_PRICE = 15


class Beverage(ABC):
    """Абстракція напою: від неї залежить клієнтський код."""

    @abstractmethod
    def description(self):
        """Повертає опис напою."""

    @abstractmethod
    def cost(self):
        """Повертає ціну напою."""


class Espresso(Beverage):
    """Еспресо."""

    def description(self):
        """Повертає назву."""
        return "Espresso"

    def cost(self):
        """Повертає ціну."""
        return ESPRESSO_PRICE


class Tea(Beverage):
    """Чай."""

    def description(self):
        """Повертає назву."""
        return "Tea"

    def cost(self):
        """Повертає ціну."""
        return TEA_PRICE


class Condiment(Beverage):
    """Decorator: обгортає напій і додає добавку до опису та ціни."""

    NAME = ""
    PRICE = 0

    def __init__(self, beverage):
        """Приймає будь-який напій, у тому числі вже з добавками."""
        if not isinstance(beverage, Beverage):
            raise TypeError("Очікується об'єкт Beverage")
        self._beverage = beverage

    def description(self):
        """Повертає опис напою з добавкою."""
        return f"{self._beverage.description()}, {self.NAME}"

    def cost(self):
        """Повертає ціну напою з добавкою."""
        return self._beverage.cost() + self.PRICE


class Milk(Condiment):
    """Молоко."""

    NAME = "Milk"
    PRICE = MILK_PRICE


class Sugar(Condiment):
    """Цукор."""

    NAME = "Sugar"
    PRICE = SUGAR_PRICE


class Caramel(Condiment):
    """Карамель."""

    NAME = "Caramel"
    PRICE = CARAMEL_PRICE
