class Stack:
    """Композиція: стек створює і ховає власний список, не успадковує його."""

    def __init__(self):
        """Створює порожній стек."""
        self._items = []

    def push(self, item):
        """Додає елемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Забирає й повертає верхній елемент."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items.pop()

    def peek(self):
        """Повертає верхній елемент, не забираючи його."""
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items[-1]

    def size(self):
        """Повертає кількість елементів."""
        return len(self._items)
