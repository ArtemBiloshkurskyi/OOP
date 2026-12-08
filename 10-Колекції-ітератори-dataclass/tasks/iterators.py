def _ensure_count(n):
    """Перевіряє, що n є цілим числом >= 0."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n має бути цілим числом >= 0")


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі; після вичерпання порожній."""

    def __init__(self, n):
        """Створює ітератор для n чисел."""
        _ensure_count(n)
        self._remaining = n
        self._current = 0
        self._following = 1

    def __iter__(self):
        """Повертає сам ітератор (тому він одноразовий)."""
        return self

    def __next__(self):
        """Повертає наступне число або кидає StopIteration."""
        if self._remaining == 0:
            raise StopIteration
        self._remaining -= 1
        value = self._current
        self._current, self._following = (
            self._following, self._current + self._following)
        return value


class Countdown:
    """Ітерований клас: кожен __iter__ створює новий незалежний обхід."""

    def __init__(self, n):
        """Створює відлік n, n-1, ..., 1."""
        _ensure_count(n)
        self._n = n

    def __iter__(self):
        """Створює новий ліниво обчислюваний обхід."""
        yield from range(self._n, 0, -1)
