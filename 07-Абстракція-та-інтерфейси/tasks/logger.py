import sys
from abc import ABC, abstractmethod

INFO = "INFO"
ERROR = "ERROR"


class Logger(ABC):
    """Інтерфейс журналу: єдиний метод log(level, msg)."""

    @abstractmethod
    def log(self, level, msg):
        """Записує повідомлення із заданим рівнем."""


class ListLogger(Logger):
    """Зберігає повідомлення в списку."""

    def __init__(self):
        """Створює порожній журнал."""
        self._records = []

    @property
    def records(self):
        """Повертає копію списку пар (рівень, повідомлення)."""
        return list(self._records)

    def log(self, level, msg):
        """Додає запис до списку."""
        self._records.append((level, msg))


class StreamLogger(Logger):
    """Пише повідомлення в потік, наприклад у файл чи консоль."""

    def __init__(self, stream):
        """Створює журнал; потік має мати метод write()."""
        if not callable(getattr(stream, "write", None)):
            raise ValueError("Потік має мати метод write()")
        self._stream = stream

    def log(self, level, msg):
        """Пише рядок «[рівень] повідомлення» у потік."""
        self._stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Журнал, що нічого не записує."""

    def log(self, level, msg):
        """Нічого не робить."""


class OrderService:
    """Сервіс замовлень, що залежить лише від інтерфейсу Logger."""

    def __init__(self, logger):
        """Створює сервіс із будь-якою реалізацією журналу."""
        if not isinstance(logger, Logger):
            raise TypeError("Очікується об'єкт Logger")
        self._logger = logger

    def place(self, item, quantity):
        """Приймає замовлення; успіх і помилку записує в журнал."""
        valid = (isinstance(item, str) and item.strip()
                 and isinstance(quantity, int) and quantity > 0)
        if not valid:
            self._logger.log(ERROR, f"Некоректне замовлення: {item!r}")
            raise ValueError("Некоректне замовлення")
        self._logger.log(INFO, f"Замовлення прийнято: {item} x{quantity}")
        return item, quantity


def demo():
    """Показує сервіс замовлень з різними реалізаціями журналу."""
    for logger in (ListLogger(), StreamLogger(sys.stdout), NullLogger()):
        service = OrderService(logger)
        service.place("Книга", 2)
        try:
            service.place("", 1)
        except ValueError:
            print("Помилкове замовлення відхилено")
    try:
        Logger()
    except TypeError as error:
        print("Logger() заборонено:", error)


if __name__ == "__main__":
    demo()
