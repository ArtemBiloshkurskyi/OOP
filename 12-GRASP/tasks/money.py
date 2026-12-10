from abc import ABC, abstractmethod
from dataclasses import dataclass
from numbers import Real

MONEY_DIGITS = 2


class RateProvider(ABC):
    """GRASP Protected Variations: інтерфейс ховає, звідки беруться курси."""

    @abstractmethod
    def rate(self, from_code, to_code):
        """Повертає курс обміну з однієї валюти в іншу."""


class FixedRates(RateProvider):
    """Фіксовані курси зі словника «(з, до) - курс»."""

    def __init__(self, rates):
        """Створює провайдера; курси копіюються."""
        if not isinstance(rates, dict):
            raise ValueError("Курси мають бути словником")
        self._rates = dict(rates)

    def rate(self, from_code, to_code):
        """Повертає курс або кидає ValueError, якщо його немає."""
        if (from_code, to_code) not in self._rates:
            raise ValueError(f"Немає курсу {from_code}->{to_code}")
        return self._rates[(from_code, to_code)]


class CachedRates(RateProvider):
    """Обгортка: рахує звернення до джерела, повторні запити бере з кешу."""

    def __init__(self, source):
        """Створює обгортку над іншим провайдером."""
        if not isinstance(source, RateProvider):
            raise TypeError("Очікується об'єкт RateProvider")
        self._source = source
        self._cache = {}
        self._source_calls = 0

    @property
    def source_calls(self):
        """Повертає, скільки разів питали джерело."""
        return self._source_calls

    def rate(self, from_code, to_code):
        """Повертає курс із кешу або з джерела."""
        key = (from_code, to_code)
        if key not in self._cache:
            self._source_calls += 1
            self._cache[key] = self._source.rate(from_code, to_code)
        return self._cache[key]


@dataclass(frozen=True)
class Money:
    """GRASP Protected Variations: Money залежить лише від RateProvider."""

    amount: float
    currency: str

    def __post_init__(self):
        """Перевіряє суму й валюту."""
        if not isinstance(self.amount, Real) or self.amount < 0:
            raise ValueError("Сума має бути числом >= 0")
        if not isinstance(self.currency, str) or not self.currency:
            raise ValueError("Валюта має бути непорожнім рядком")

    def convert(self, to, provider):
        """Повертає нову суму у валюті to за курсом провайдера."""
        if not isinstance(provider, RateProvider):
            raise TypeError("Очікується об'єкт RateProvider")
        if to == self.currency:
            return self
        rate = provider.rate(self.currency, to)
        return Money(round(self.amount * rate, MONEY_DIGITS), to)
