from dataclasses import dataclass, replace
from numbers import Real

DEFAULT_CURRENCY = "UAH"


@dataclass(frozen=True)
class Money:
    """Незмінна сума: frozen=True дає хешованість і забороняє зміну полів."""

    amount: float
    currency: str = DEFAULT_CURRENCY

    def __post_init__(self):
        """Перевіряє суму та валюту."""
        if not isinstance(self.amount, Real) or self.amount < 0:
            raise ValueError("Сума має бути числом >= 0")
        if not isinstance(self.currency, str) or not self.currency:
            raise ValueError("Валюта має бути непорожнім рядком")

    def add(self, other):
        """Повертає нову суму; валюти мають збігатися."""
        if not isinstance(other, Money):
            raise TypeError("Очікується об'єкт Money")
        if other.currency != self.currency:
            raise ValueError("Суми мають бути в одній валюті")
        return replace(self, amount=self.amount + other.amount)
