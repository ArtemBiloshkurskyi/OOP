from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    """Замовлення: номер і сума."""

    number: int
    total: float


class OrderRepository(ABC):
    """Абстракція сховища замовлень."""

    @abstractmethod
    def save(self, order):
        """Зберігає замовлення."""


class Notifier(ABC):
    """Абстракція сповіщення."""

    @abstractmethod
    def send(self, message):
        """Надсилає повідомлення."""


class OrderService:
    """Приймає замовлення; залежності отримує ззовні (D з SOLID)."""

    def __init__(self, repository, notifier):
        """Створює сервіс із репозиторієм і сповіщувачем."""
        self._repository = repository
        self._notifier = notifier

    def place(self, order):
        """Зберігає замовлення й повідомляє про нього."""
        if not isinstance(order, Order):
            raise TypeError("Очікується об'єкт Order")
        self._repository.save(order)
        self._notifier.send(f"Замовлення №{order.number} прийнято")
