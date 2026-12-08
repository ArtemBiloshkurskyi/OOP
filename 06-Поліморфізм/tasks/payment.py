from numbers import Real

CARD_RATE = 0.015
PAYPAL_RATE = 0.03
PAYPAL_FIXED_FEE = 5
CRYPTO_RATE = 0.005
MONEY_DIGITS = 2


class PaymentMethod:
    """Спосіб оплати з єдиним методом pay(amount)."""

    def pay(self, amount):
        """Повертає пару (списано, комісія) для суми amount."""
        if not isinstance(amount, Real) or amount <= 0:
            raise ValueError("Сума має бути додатним числом")
        fee = round(self._commission(amount), MONEY_DIGITS)
        return round(amount + fee, MONEY_DIGITS), fee

    def _commission(self, amount):
        """Рахує комісію; кожен спосіб робить це по-своєму."""
        raise NotImplementedError("Спосіб має реалізувати _commission")


class Card(PaymentMethod):
    """Оплата карткою: 1.5 % комісії."""

    def _commission(self, amount):
        """Повертає комісію картки."""
        return amount * CARD_RATE


class PayPal(PaymentMethod):
    """Оплата через PayPal: 3 % плюс 5 грн."""

    def _commission(self, amount):
        """Повертає комісію PayPal."""
        return amount * PAYPAL_RATE + PAYPAL_FIXED_FEE


class Crypto(PaymentMethod):
    """Оплата криптовалютою: 0.5 % комісії."""

    def _commission(self, amount):
        """Повертає комісію за криптоплатіж."""
        return amount * CRYPTO_RATE


def _fee_of(method, amount):
    """Повертає комісію, яку взяв би спосіб оплати."""
    _, fee = method.pay(amount)
    return fee


def cheapest(methods, amount):
    """Повертає спосіб оплати з найменшою комісією для суми."""
    if not methods:
        raise ValueError("Список способів оплати порожній")
    return min(methods, key=lambda method: _fee_of(method, amount))


def demo():
    """Показує оплату через список різних способів."""
    methods = [Card(), PayPal(), Crypto()]
    for method in methods:
        print(method.__class__.__name__, method.pay(1000))
    print("Найдешевший:", cheapest(methods, 1000).__class__.__name__)


if __name__ == "__main__":
    demo()
