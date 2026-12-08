from numbers import Real


class BankError(Exception):
    """Спільний базовий виняток для всіх помилок банківського рахунку."""


class InsufficientFundsError(BankError):
    """Недостатньо коштів; зберігає баланс і потрібну суму."""

    def __init__(self, balance, needed):
        """Запам'ятовує баланс і суму, яку намагались зняти."""
        super().__init__(
            f"Недостатньо коштів: баланс {balance}, потрібно {needed}")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Операція над закритим рахунком; зберігає назву операції."""

    def __init__(self, operation):
        """Запам'ятовує, яку операцію намагались виконати."""
        super().__init__(f"Рахунок закрито, операція {operation} неможлива")
        self.operation = operation


class Account:
    """Банківський рахунок, що кидає власні винятки."""

    def __init__(self, balance=0):
        """Створює рахунок; початковий баланс не може бути від'ємним."""
        if not isinstance(balance, Real) or balance < 0:
            raise ValueError("Баланс має бути числом >= 0")
        self._balance = balance
        self._closed = False

    @property
    def balance(self):
        """Повертає баланс (лише читання)."""
        return self._balance

    @property
    def is_closed(self):
        """Повертає True, якщо рахунок закрито."""
        return self._closed

    def deposit(self, amount):
        """Поповнює відкритий рахунок на додатну суму."""
        self._ensure_open("deposit")
        self._ensure_positive(amount)
        self._balance += amount

    def withdraw(self, amount):
        """Знімає кошти з відкритого рахунку."""
        self._ensure_open("withdraw")
        self._ensure_positive(amount)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def close(self):
        """Закриває рахунок."""
        self._closed = True

    def _ensure_open(self, operation):
        """Кидає AccountClosedError, якщо рахунок закрито."""
        if self._closed:
            raise AccountClosedError(operation)

    @staticmethod
    def _ensure_positive(amount):
        """Перевіряє, що сума є додатним числом."""
        if not isinstance(amount, Real) or amount <= 0:
            raise ValueError("Сума має бути додатним числом")
