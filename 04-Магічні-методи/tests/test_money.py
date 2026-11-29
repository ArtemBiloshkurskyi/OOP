import pytest

from money import Money


def test_add_and_sub_return_new_objects():
    first, second = Money(1000, "UAH"), Money(250, "UAH")
    assert first + second == Money(1250, "UAH")
    assert first - second == Money(750, "UAH")
    assert str(first) == "10.00 UAH"
    assert str(second) == "2.50 UAH"


def test_different_currencies_raise_error():
    uah, usd = Money(100, "UAH"), Money(100, "USD")
    with pytest.raises(ValueError):
        uah + usd
    with pytest.raises(ValueError):
        uah - usd
    with pytest.raises(ValueError):
        uah < usd
    assert uah != usd


def test_multiplication_by_number():
    money = Money(1000, "UAH")
    assert money * 3 == Money(3000, "UAH")
    assert 2 * money == Money(2000, "UAH")
    assert money * 0.25 == Money(250, "UAH")


def test_comparisons_and_hash():
    assert Money(100, "UAH") < Money(200, "UAH")
    assert Money(200, "UAH") >= Money(200, "UAH")
    assert hash(Money(5, "UAH")) == hash(Money(5, "UAH"))


def test_bool_is_false_only_for_zero():
    assert not Money(0, "UAH")
    assert Money(1, "UAH")
    assert Money(-1, "UAH")


def test_sum_of_list_uses_radd_with_zero():
    items = [Money(100, "UAH"), Money(250, "UAH"), Money(50, "UAH")]
    assert sum(items) == Money(400, "UAH")
    assert sum([]) == 0
    assert len(items) == 3


def test_str_and_repr():
    assert str(Money(1250, "UAH")) == "12.50 UAH"
    assert str(Money(5, "UAH")) == "0.05 UAH"
    assert str(Money(-5, "UAH")) == "-0.05 UAH"
    assert repr(Money(5, "UAH")) == "Money(5, 'UAH')"


@pytest.mark.parametrize("kopecks, currency", [
    (1.5, "UAH"), ("5", "UAH"), (5, ""), (5, None)])
def test_invalid_values_raise_error(kopecks, currency):
    with pytest.raises(ValueError):
        Money(kopecks, currency)


def test_incompatible_types_give_not_implemented():
    money = Money(100, "UAH")
    assert money.__add__(5) is NotImplemented
    assert money.__sub__("a") is NotImplemented
    assert money.__mul__("a") is NotImplemented
    assert money.__radd__(5) is NotImplemented
    assert money.__eq__(100) is NotImplemented
    with pytest.raises(TypeError):
        money + 5
    with pytest.raises(TypeError):
        5 + money
