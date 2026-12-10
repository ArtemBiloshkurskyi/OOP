from sort_strategies import SortStrategy


class Sorter:
    """Strategy (контекст): сортує за поточною стратегією."""

    def __init__(self, strategy):
        """Приймає стратегію."""
        self.set_strategy(strategy)

    def set_strategy(self, strategy):
        """Змінює стратегію під час виконання."""
        if not isinstance(strategy, SortStrategy):
            raise TypeError("Очікується об'єкт SortStrategy")
        self._strategy = strategy

    def sort(self, items):
        """Повертає відсортований список."""
        return self._strategy.sort(items)


class _Counted:
    """Обгортка значення, що рахує кожне порівняння «<»."""

    def __init__(self, value, on_compare):
        """Запам'ятовує значення й функцію-лічильник."""
        self.value = value
        self._on_compare = on_compare

    def __lt__(self, other):
        """Рахує порівняння й порівнює значення."""
        self._on_compare()
        return self.value < other.value


class CountingStrategy(SortStrategy):
    """Strategy (декоратор стратегії): рахує порівняння іншої стратегії."""

    def __init__(self, inner):
        """Приймає стратегію, за якою сортувати."""
        if not isinstance(inner, SortStrategy):
            raise TypeError("Очікується об'єкт SortStrategy")
        self._inner = inner
        self._comparisons = 0

    @property
    def comparisons(self):
        """Повертає кількість порівнянь останнього сортування."""
        return self._comparisons

    def sort(self, items):
        """Сортує внутрішньою стратегією й рахує порівняння."""
        self._comparisons = 0
        wrapped = [_Counted(item, self._tick) for item in items]
        return [item.value for item in self._inner.sort(wrapped)]

    def _tick(self):
        """Збільшує лічильник на одиницю."""
        self._comparisons += 1
