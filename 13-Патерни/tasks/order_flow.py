from order_states import New


class Order:
    """State (контекст): замовлення делегує переходи поточному стану."""

    def __init__(self, state=None):
        """Створює замовлення у стані New або в наданому стані."""
        self._state = state if state is not None else New()

    @property
    def status(self):
        """Повертає назву поточного стану."""
        return self._state.NAME

    def pay(self):
        """Оплачує замовлення."""
        self._state = self._state.pay()

    def ship(self):
        """Відправляє замовлення."""
        self._state = self._state.ship()

    def deliver(self):
        """Доставляє замовлення."""
        self._state = self._state.deliver()

    def cancel(self):
        """Скасовує замовлення."""
        self._state = self._state.cancel()
