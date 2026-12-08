from bisect import bisect_left, insort


class SortedList:
    """Колекція, що завжди відсортована; пошук і вставка через bisect."""

    def __init__(self, items=()):
        """Створює колекцію з елементів, одразу сортуючи їх."""
        self._items = sorted(items)

    def add(self, item):
        """Додає елемент на правильне місце."""
        insort(self._items, item)

    def remove(self, item):
        """Видаляє елемент; якщо його немає, кидає ValueError."""
        index = self._index_of(item)
        if index is None:
            raise ValueError(f"{item!r} немає в колекції")
        del self._items[index]

    def __contains__(self, item):
        """Перевіряє наявність двійковим пошуком."""
        return self._index_of(item) is not None

    def __len__(self):
        """Повертає кількість елементів."""
        return len(self._items)

    def __getitem__(self, index):
        """Повертає елемент за індексом (для зрізу список)."""
        return self._items[index]

    def __iter__(self):
        """Повертає ітератор по відсортованих елементах."""
        return iter(self._items)

    def __repr__(self):
        """Повертає зрозумілий запис колекції."""
        return f"SortedList({self._items!r})"

    def _index_of(self, item):
        """Повертає індекс елемента двійковим пошуком або None."""
        index = bisect_left(self._items, item)
        if index < len(self._items) and self._items[index] == item:
            return index
        return None
