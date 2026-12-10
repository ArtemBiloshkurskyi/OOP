from abc import ABC, abstractmethod
from numbers import Real


class Observer(ABC):
    """Абстракція підписника: від неї залежить суб'єкт."""

    @abstractmethod
    def update(self, symbol, price):
        """Отримує повідомлення про нову ціну."""


class Stock:
    """Observer (суб'єкт): акція, що сповіщає підписників про ціну."""

    def __init__(self, symbol, price):
        """Створює акцію з символом і початковою ціною."""
        if not isinstance(symbol, str) or not symbol.strip():
            raise ValueError("Символ не може бути порожнім")
        self._symbol = symbol.strip()
        self._price = self._check_price(price)
        self._observers = []

    @property
    def price(self):
        """Повертає поточну ціну."""
        return self._price

    def attach(self, observer):
        """Підписує спостерігача."""
        if observer in self._observers:
            raise ValueError("Спостерігач уже підписаний")
        self._observers.append(observer)

    def detach(self, observer):
        """Відписує спостерігача."""
        if observer not in self._observers:
            raise ValueError("Спостерігач не підписаний")
        self._observers.remove(observer)

    def set_price(self, price):
        """Змінює ціну й сповіщає всіх підписників."""
        self._price = self._check_price(price)
        for observer in list(self._observers):
            observer.update(self._symbol, self._price)

    @staticmethod
    def _check_price(price):
        """Перевіряє, що ціна є числом >= 0."""
        if not isinstance(price, Real) or price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        return price
