class Weight:
    """Вага в кілограмах; порівнюється через метод __lt__."""

    def __init__(self, kilograms):
        """Створює вагу; значення не може бути від'ємним."""
        if not isinstance(kilograms, (int, float)) or kilograms < 0:
            raise ValueError("Вага має бути числом >= 0")
        self.kilograms = kilograms

    def __lt__(self, other):
        """Порівнює ваги за кілограмами."""
        if not isinstance(other, Weight):
            return NotImplemented
        return self.kilograms < other.kilograms

    def __repr__(self):
        """Повертає зрозумілий запис ваги."""
        return f"Weight({self.kilograms})"


def largest(items, key=None):
    """Повертає найбільший елемент (за key або за природним порядком)."""
    items = list(items)
    if not items:
        raise ValueError("Послідовність порожня")
    return max(items, key=key)


class TypedList:
    """Список, що приймає лише елементи заданого типу."""

    def __init__(self, item_type):
        """Створює порожній список для елементів типу item_type."""
        if not isinstance(item_type, type):
            raise ValueError("Очікується тип, наприклад int")
        self._item_type = item_type
        self._items = []

    def append(self, item):
        """Додає елемент; для чужого типу кидає TypeError."""
        if not isinstance(item, self._item_type):
            raise TypeError(f"Очікується {self._item_type.__name__}")
        self._items.append(item)

    def __len__(self):
        """Повертає кількість елементів."""
        return len(self._items)

    def __iter__(self):
        """Дозволяє обходити елементи у циклі for."""
        return iter(self._items)

    def __getitem__(self, index):
        """Повертає елемент за індексом."""
        return self._items[index]


def demo():
    """Показує largest для чисел, рядків і власного класу."""
    print(largest([3, 9, 4]), largest(["a", "zz", "m"]))
    print(largest(["a", "zz", "mmm"], key=len))
    print(largest([Weight(5), Weight(12), Weight(7)]))
    numbers = TypedList(int)
    numbers.append(1)
    print(list(numbers), largest(numbers))


if __name__ == "__main__":
    demo()
