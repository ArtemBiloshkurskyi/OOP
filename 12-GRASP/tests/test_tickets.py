import pytest

from tickets import Adult, Child, Group, Senior, total


def test_prices_by_type():
    assert Adult().price(100) == 100
    assert Child().price(100) == 50
    assert Senior().price(100) == 70


def test_total_mixed():
    assert total([Adult(), Child(), Senior()], 100) == 220
    assert total([], 100) == 0


def test_group_discount_without_changing_total():
    assert Group(5).price(100) == 450
    assert total([Group(2), Adult()], 100) == 280


@pytest.mark.parametrize("size", [0, -1, 1.5, "3"])
def test_group_invalid_size(size):
    with pytest.raises(ValueError):
        Group(size)


@pytest.mark.parametrize("base", [-1, "100"])
def test_invalid_base(base):
    with pytest.raises(ValueError):
        Adult().price(base)
