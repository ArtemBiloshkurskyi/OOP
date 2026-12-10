from commands import Command


class AddItemCommand(Command):
    """Command: додає товар у кошик."""

    def __init__(self, product):
        """Запам'ятовує товар."""
        self._product = product

    def execute(self, cart):
        """Додає товар."""
        cart.add(self._product)

    def undo(self, cart):
        """Прибирає товар."""
        cart.remove(self._product)


class RemoveItemCommand(Command):
    """Command: видаляє товар з кошика."""

    def __init__(self, product):
        """Запам'ятовує товар."""
        self._product = product

    def execute(self, cart):
        """Видаляє товар."""
        cart.remove(self._product)

    def undo(self, cart):
        """Повертає товар."""
        cart.add(self._product)
