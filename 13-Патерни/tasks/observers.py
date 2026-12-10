from stock import Observer


class PriceLogger(Observer):
    """Observer: пише історію цін."""

    def __init__(self):
        """Створює порожню історію."""
        self._history = []

    def update(self, symbol, price):
        """Додає запис в історію."""
        self._history.append((symbol, price))

    def history(self):
        """Повертає кортеж пар (символ, ціна)."""
        return tuple(self._history)


class AlertObserver(Observer):
    """Observer: повідомляє, коли ціна перевищила поріг."""

    def __init__(self, threshold):
        """Запам'ятовує поріг."""
        self._threshold = threshold
        self._alerts = []

    def update(self, symbol, price):
        """Створює сповіщення, якщо ціна строго вища за поріг."""
        if price > self._threshold:
            self._alerts.append(
                f"{symbol}: {price} перевищує {self._threshold}")

    def alerts(self):
        """Повертає кортеж сповіщень."""
        return tuple(self._alerts)
