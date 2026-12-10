from abc import ABC, abstractmethod


class SortStrategy(ABC):
    """Абстракція стратегії: сортує, порівнюючи лише через «<»."""

    @abstractmethod
    def sort(self, items):
        """Повертає новий відсортований список."""


class BubbleSort(SortStrategy):
    """Strategy: сортування бульбашкою."""

    def sort(self, items):
        """Сортує обміном сусідніх елементів."""
        result = list(items)
        for end in range(len(result) - 1, 0, -1):
            for i in range(end):
                if result[i + 1] < result[i]:
                    result[i], result[i + 1] = result[i + 1], result[i]
        return result


class InsertionSort(SortStrategy):
    """Strategy: сортування вставками."""

    def sort(self, items):
        """Вставляє кожен елемент на своє місце."""
        result = list(items)
        for i in range(1, len(result)):
            item = result[i]
            j = i - 1
            while j >= 0 and item < result[j]:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = item
        return result


class MergeSort(SortStrategy):
    """Strategy: сортування злиттям."""

    def sort(self, items):
        """Ділить навпіл, сортує половини й зливає."""
        items = list(items)
        if len(items) <= 1:
            return items
        middle = len(items) // 2
        return self._merge(self.sort(items[:middle]),
                           self.sort(items[middle:]))

    def _merge(self, left, right):
        """Зливає два відсортовані списки."""
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if right[j] < left[i]:
                result.append(right[j])
                j += 1
            else:
                result.append(left[i])
                i += 1
        return result + left[i:] + right[j:]
