from abc import ABC, abstractmethod


class CartListener(ABC):
    """Абстракція слухача кошика: від неї залежить Cart."""

    @abstractmethod
    def on_change(self, event, product):
        """Отримує подію «added» або «removed»."""


class CartLog(CartListener):
    """Observer: записує події кошика."""

    def __init__(self):
        """Створює порожній журнал."""
        self._events = []

    def on_change(self, event, product):
        """Додає запис про подію."""
        self._events.append(f"{event}: {product.name}")

    def events(self):
        """Повертає кортеж записів."""
        return tuple(self._events)


class Cart:
    """Observer (суб'єкт): кошик сповіщає слухачів про зміни."""

    def __init__(self):
        """Створює порожній кошик."""
        self._items = []
        self._listeners = []

    def subscribe(self, listener):
        """Підписує слухача."""
        self._listeners.append(listener)

    def add(self, product):
        """Додає товар і сповіщає слухачів."""
        self._items.append(product)
        self._notify("added", product)

    def remove(self, product):
        """Видаляє товар; відсутній кидає ValueError."""
        if product not in self._items:
            raise ValueError("Товару немає в кошику")
        self._items.remove(product)
        self._notify("removed", product)

    def items(self):
        """Повертає кортеж товарів."""
        return tuple(self._items)

    def total(self, discount):
        """Повертає суму з ПДВ після знижки."""
        subtotal = sum(item.price_with_vat() for item in self._items)
        return discount.apply(subtotal)

    def _notify(self, event, product):
        """Розсилає подію всім слухачам."""
        for listener in self._listeners:
            listener.on_change(event, product)
