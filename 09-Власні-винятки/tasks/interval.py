from numbers import Real


class InvariantError(ValueError):
    """Порушення інваріанта lo <= hi; зберігає значення, що не пройшли."""

    def __init__(self, lo, hi):
        """Запам'ятовує відхилені межі."""
        super().__init__(f"Порушено інваріант lo <= hi: lo={lo}, hi={hi}")
        self.lo = lo
        self.hi = hi


class Interval:
    """Відрізок [lo, hi] з інваріантом lo <= hi."""

    def __init__(self, lo, hi):
        """Створює відрізок; інваріант має виконуватись."""
        self._lo, self._hi = self._checked(lo, hi)

    @property
    def lo(self):
        """Повертає ліву межу (лише читання)."""
        return self._lo

    @property
    def hi(self):
        """Повертає праву межу (лише читання)."""
        return self._hi

    def shift(self, d):
        """Зсуває відрізок на d."""
        self._lo, self._hi = self._checked(self._lo + d, self._hi + d)

    def widen(self, k):
        """Розширює на k з обох боків (від'ємне k звужує)."""
        self._lo, self._hi = self._checked(self._lo - k, self._hi + k)

    def set_lo(self, x):
        """Встановлює ліву межу."""
        self._lo, self._hi = self._checked(x, self._hi)

    @staticmethod
    def _checked(lo, hi):
        """Повертає межі, якщо інваріант виконується, інакше кидає помилку."""
        if not isinstance(lo, Real) or not isinstance(hi, Real):
            raise ValueError("Межі мають бути числами")
        if lo > hi:
            raise InvariantError(lo, hi)
        return lo, hi
