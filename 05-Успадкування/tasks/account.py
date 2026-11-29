from numbers import Real

PERCENT = 100


class Account:
    """Рахунок із балансом; знімати можна не більше, ніж є."""

    def __init__(self, balance):
        self._ensure_non_negative(balance)
        self._balance = balance

    @property
    def balance(self):
        """Повертає баланс (лише читання)."""
        return self._balance

    def withdraw(self, amount):
        """Знімає кошти; баланс не може стати від'ємним."""
        self._ensure_positive(amount)
        if amount > self._balance:
            raise ValueError("Недостатньо коштів на рахунку")
        self._balance -= amount

    @staticmethod
    def _ensure_non_negative(value):
        """Перевіряє, що значення є невід'ємним числом."""
        if not isinstance(value, Real) or value < 0:
            raise ValueError("Значення має бути числом >= 0")

    @staticmethod
    def _ensure_positive(amount):
        """Перевіряє, що сума є додатним числом."""
        if not isinstance(amount, Real) or amount <= 0:
            raise ValueError("Сума має бути додатним числом")


class SavingsAccount(Account):
    """Накопичувальний рахунок із відсотком."""

    def __init__(self, balance, rate):
        super().__init__(balance)
        self._ensure_non_negative(rate)
        self.rate = rate

    def add_interest(self):
        """Нараховує відсоток на поточний баланс."""
        self._balance += self._balance * self.rate / PERCENT


class CheckingAccount(Account):
    """Поточний рахунок, що дозволяє овердрафт до ліміту."""

    def __init__(self, balance, overdraft_limit):
        super().__init__(balance)
        self._ensure_non_negative(overdraft_limit)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        """Знімає кошти, баланс може піти в мінус до ліміту."""
        self._ensure_positive(amount)
        if amount > self._balance + self.overdraft_limit:
            raise ValueError("Перевищено ліміт овердрафту")
        self._balance -= amount
