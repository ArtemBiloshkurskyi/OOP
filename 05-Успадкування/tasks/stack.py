MIN_SIZE = 1


class StackFullError(Exception):
    """Помилка: в обмеженому стеку немає місця для нового елемента."""


class Stack:
    """Стек: останнім додали, першим забрали."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Додає елемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Забирає й повертає верхній елемент."""
        if self.is_empty():
            raise IndexError("Стек порожній")
        return self._items.pop()

    def peek(self):
        """Повертає верхній елемент, не забираючи його."""
        if self.is_empty():
            raise IndexError("Стек порожній")
        return self._items[-1]

    def size(self):
        """Повертає кількість елементів."""
        return len(self._items)

    def is_empty(self):
        """Повертає True, якщо стек порожній."""
        return not self._items


class LimitedStack(Stack):
    """Стек з обмеженим розміром."""

    def __init__(self, max_size):
        super().__init__()
        if not isinstance(max_size, int) or max_size < MIN_SIZE:
            raise ValueError("Максимальний розмір має бути цілим >= 1")
        self.max_size = max_size

    def push(self, item):
        """Додає елемент, а при переповненні кидає StackFullError."""
        if self.size() >= self.max_size:
            raise StackFullError("Стек переповнений")
        super().push(item)


class CountingStack(Stack):
    """Стек, що рахує кількість викликів push."""

    def __init__(self):
        super().__init__()
        self.push_calls = 0

    def push(self, item):
        """Рахує виклик і додає елемент."""
        self.push_calls += 1
        super().push(item)
