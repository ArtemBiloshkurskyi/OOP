from dataclasses import FrozenInstanceError

import pytest

from money import Money


def test_add_returns_new_object():
    first, second = Money(100), Money(50)
    total = first.add(second)
    assert total == Money(150)
    assert total is not first and total is not second
    assert first == Money(100) and second == Money(50)


def test_money_is_hashable_set_and_dict_key():
    assert len({Money(5), Money(5), Money(6)}) == 2
    prices = {Money(10, "USD"): "ключ"}
    assert prices[Money(10, "USD")] == "ключ"
    assert hash(Money(5)) == hash(Money(5))


def test_changing_a_field_raises_frozen_error():
    money = Money(100)
    with pytest.raises(FrozenInstanceError):
        money.amount = 1
    with pytest.raises(FrozenInstanceError):
        money.currency = "USD"
    assert money == Money(100)


def test_default_currency_and_zero_amount():
    assert Money(0).currency == "UAH"
    assert Money(0).add(Money(0)) == Money(0)


def test_different_currencies_cannot_be_added():
    with pytest.raises(ValueError):
        Money(1, "UAH").add(Money(1, "USD"))


@pytest.mark.parametrize("amount, currency", [(-1, "UAH"), ("5", "UAH"),
                                              (None, "UAH"), (5, ""),
                                              (5, None)])
def test_invalid_values_raise_error(amount, currency):
    with pytest.raises(ValueError):
        Money(amount, currency)


def test_add_rejects_non_money():
    with pytest.raises(TypeError):
        Money(1).add(5)
