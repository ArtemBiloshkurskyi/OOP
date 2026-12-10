class InvalidTransition(Exception):
    """Недопустимий перехід між станами замовлення."""


class OrderState:
    """State: базовий стан; усі переходи заборонені, нащадки дозволяють."""

    NAME = ""

    def pay(self):
        """Оплата."""
        return self._deny("pay")

    def ship(self):
        """Відправлення."""
        return self._deny("ship")

    def deliver(self):
        """Доставка."""
        return self._deny("deliver")

    def cancel(self):
        """Скасування."""
        return self._deny("cancel")

    def _deny(self, action):
        """Кидає InvalidTransition для забороненої дії."""
        raise InvalidTransition(f"Не можна {action} у стані {self.NAME}")


class New(OrderState):
    """State: нове замовлення."""

    NAME = "New"

    def pay(self):
        """Переходить у Paid."""
        return Paid()

    def cancel(self):
        """Переходить у Cancelled."""
        return Cancelled()


class Paid(OrderState):
    """State: оплачене замовлення."""

    NAME = "Paid"

    def ship(self):
        """Переходить у Shipped."""
        return Shipped()

    def cancel(self):
        """Переходить у Cancelled."""
        return Cancelled()


class Shipped(OrderState):
    """State: відправлене замовлення."""

    NAME = "Shipped"

    def deliver(self):
        """Переходить у Delivered."""
        return Delivered()


class Delivered(OrderState):
    """State: доставлене замовлення (кінцевий стан)."""

    NAME = "Delivered"


class Cancelled(OrderState):
    """State: скасоване замовлення (кінцевий стан)."""

    NAME = "Cancelled"
