from functools import total_ordering
from numbers import Real

KOPECKS_PER_UNIT = 100


@total_ordering
class Money:
    """Грошова сума в копійках із валютою; різні валюти не змішуються."""

    def __init__(self, kopecks, currency):
        if not isinstance(kopecks, int):
            raise ValueError("Копійки мають бути цілим числом")
        if not isinstance(currency, str) or not currency:
            raise ValueError("Валюта має бути непорожнім рядком")
        self._kopecks = kopecks
        self._currency = currency

    def __repr__(self):
        return f"Money({self._kopecks}, {self._currency!r})"

    def __str__(self):
        sign = "-" if self._kopecks < 0 else ""
        units, kopecks = divmod(abs(self._kopecks), KOPECKS_PER_UNIT)
        return f"{sign}{units}.{kopecks:02d} {self._currency}"

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._ensure_same_currency(other)
        return Money(self._kopecks + other._kopecks, self._currency)

    def __radd__(self, other):
        if other == 0:
            return Money(self._kopecks, self._currency)
        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._ensure_same_currency(other)
        return Money(self._kopecks - other._kopecks, self._currency)

    def __mul__(self, number):
        if not isinstance(number, Real):
            return NotImplemented
        return Money(round(self._kopecks * number), self._currency)

    def __rmul__(self, number):
        return self.__mul__(number)

    def __bool__(self):
        return self._kopecks != 0

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self._kopecks == other._kopecks
                and self._currency == other._currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._ensure_same_currency(other)
        return self._kopecks < other._kopecks

    def __hash__(self):
        return hash((self._kopecks, self._currency))

    def _ensure_same_currency(self, other):
        """Кидає ValueError, якщо валюти різні."""
        if self._currency != other._currency:
            raise ValueError("Операція можлива лише в одній валюті")
