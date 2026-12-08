class UnwrapError(Exception):
    """unwrap() для err, де помилка не є винятком; зберігає її."""

    def __init__(self, error):
        """Запам'ятовує помилку, яку не вдалося розгорнути."""
        super().__init__(f"unwrap() для err: {error!r}")
        self.error = error


class Result:
    """Результат: або значення (ok), або помилка (err)."""

    def __init__(self, is_ok, payload):
        """Створює результат; зручніше користуватися ok() та err()."""
        self._is_ok = is_ok
        self._payload = payload

    @classmethod
    def ok(cls, value):
        """Створює успішний результат зі значенням."""
        return cls(True, value)

    @classmethod
    def err(cls, error):
        """Створює результат із помилкою."""
        return cls(False, error)

    def is_ok(self):
        """Повертає True, якщо результат успішний."""
        return self._is_ok

    def map(self, fn):
        """Застосовує fn до значення; err повертається без змін."""
        if not self._is_ok:
            return self
        return Result.ok(fn(self._payload))

    def unwrap(self):
        """Повертає значення або кидає помилку, якщо це err."""
        if self._is_ok:
            return self._payload
        if isinstance(self._payload, BaseException):
            raise self._payload
        raise UnwrapError(self._payload)

    def unwrap_or(self, default):
        """Повертає значення або default, якщо це err."""
        return self._payload if self._is_ok else default


def safe_div(a, b):
    """Ділить a на b і повертає Result замість винятку."""
    try:
        return Result.ok(a / b)
    except (ZeroDivisionError, TypeError) as error:
        return Result.err(error)


def parse_int(s):
    """Перетворює s на ціле число і повертає Result."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as error:
        return Result.err(error)
