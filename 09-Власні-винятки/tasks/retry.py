MIN_ATTEMPTS = 1


class RetryError(Exception):
    """Усі спроби вичерпано; зберігає список усіх помилок."""

    def __init__(self, errors):
        """Запам'ятовує помилки всіх невдалих спроб."""
        super().__init__(f"Усі спроби невдалі: {len(errors)}")
        self.errors = list(errors)


def retry(fn, attempts, exceptions):
    """Викликає fn до першого успіху; після всіх невдач кидає RetryError."""
    if not callable(fn):
        raise ValueError("fn має бути функцією")
    if not isinstance(attempts, int) or attempts < MIN_ATTEMPTS:
        raise ValueError("attempts має бути цілим числом >= 1")
    errors = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)
    raise RetryError(errors)
