import pytest

from payment import Card, Crypto, PayPal, PaymentMethod, cheapest


def test_card_takes_one_and_a_half_percent():
    debited, fee = Card().pay(100)
    assert debited == pytest.approx(101.5)
    assert fee == pytest.approx(1.5)


def test_paypal_takes_three_percent_plus_fixed_fee():
    debited, fee = PayPal().pay(100)
    assert debited == pytest.approx(108)
    assert fee == pytest.approx(8)


def test_crypto_takes_half_a_percent():
    debited, fee = Crypto().pay(100)
    assert debited == pytest.approx(100.5)
    assert fee == pytest.approx(0.5)


def test_tiny_amount_has_zero_rounded_fee():
    assert Card().pay(0.01) == (0.01, 0.0)


def test_cheapest_method_for_amount():
    methods = [Card(), PayPal(), Crypto()]
    assert cheapest(methods, 100) is methods[2]
    assert cheapest(methods[:2], 100) is methods[0]
    assert cheapest(methods[1:2], 100) is methods[1]


def test_all_methods_share_one_interface():
    for method in (Card(), PayPal(), Crypto()):
        assert isinstance(method, PaymentMethod)
        assert len(method.pay(50)) == 2


@pytest.mark.parametrize("amount", [0, -1, "100", None])
def test_invalid_amount_raises_error(amount):
    with pytest.raises(ValueError):
        Card().pay(amount)


def test_empty_methods_and_base_class_raise_errors():
    with pytest.raises(ValueError):
        cheapest([], 100)
    with pytest.raises(NotImplementedError):
        PaymentMethod().pay(10)
