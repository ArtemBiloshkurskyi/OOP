from numbers import Real

PERCENT = 100
GROUP_DISCOUNT = 10


def _ensure_base(base):
    """Перевіряє, що базова ціна є числом >= 0."""
    if not isinstance(base, Real) or base < 0:
        raise ValueError("Базова ціна має бути числом >= 0")


class Ticket:
    """GRASP Polymorphism: кожен вид квитка сам рахує ціну."""

    PERCENT_PAID = PERCENT

    def price(self, base):
        """Повертає ціну квитка від базової ціни."""
        _ensure_base(base)
        return base * self.PERCENT_PAID / PERCENT


class Adult(Ticket):
    """Дорослий квиток: повна ціна."""


class Child(Ticket):
    """Дитячий квиток: 50 відсотків ціни."""

    PERCENT_PAID = 50


class Senior(Ticket):
    """Квиток пенсіонера: 70 відсотків ціни."""

    PERCENT_PAID = 70


class Group(Ticket):
    """GRASP Polymorphism: груповий квиток має свою ціну, total() без змін."""

    def __init__(self, size):
        """Створює груповий квиток; розмір групи додатний."""
        if not isinstance(size, int) or size <= 0:
            raise ValueError("Розмір групи має бути додатним цілим")
        self._size = size

    def price(self, base):
        """Повертає ціну всієї групи зі знижкою 10 відсотків."""
        _ensure_base(base)
        return self._size * base * (PERCENT - GROUP_DISCOUNT) / PERCENT


def total(tickets, base):
    """Повертає суму цін квитків без жодного if за типом."""
    return sum(ticket.price(base) for ticket in tickets)
