from collections.abc import Sequence


class Countdown(Sequence):
    """Зворотний відлік n, n-1, ..., 1 лише з __len__ і __getitem__."""

    def __init__(self, n):
        """Створює відлік; n має бути цілим числом >= 0."""
        if not isinstance(n, int) or n < 0:
            raise ValueError("n має бути цілим числом >= 0")
        self._n = n

    def __len__(self):
        """Повертає кількість елементів."""
        return self._n

    def __getitem__(self, index):
        """Повертає елемент за індексом або список для зрізу."""
        if isinstance(index, slice):
            return [self[i] for i in range(*index.indices(self._n))]
        if not isinstance(index, int):
            raise TypeError("Індекс має бути цілим числом або зрізом")
        if not -self._n <= index < self._n:
            raise IndexError("Індекс поза межами відліку")
        return self._n - index % self._n


def demo():
    """Показує можливості, які Sequence дає безкоштовно."""
    countdown = Countdown(5)
    print(list(countdown), len(countdown), countdown[1:3])
    print("3 in:", 3 in countdown, "index(2):", countdown.index(2))
    print("count(4):", countdown.count(4), list(reversed(countdown)))
    try:
        Sequence()
    except TypeError as error:
        print("Sequence() заборонено:", error)


if __name__ == "__main__":
    demo()
