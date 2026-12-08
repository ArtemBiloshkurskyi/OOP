from dataclasses import dataclass, field

import pytest

from cart import Cart, Item


def test_add_and_total():
    cart = Cart()
    cart.add("Хліб", 40, 2)
    cart.add("Молоко", 30.5, 2)
    assert cart.total() == 141
    assert cart.items[0] == Item("Хліб", 40, 2)


def test_two_carts_do_not_share_the_list():
    first, second = Cart(), Cart()
    first.add("Хліб", 40, 1)
    assert second.items == []
    assert first.items is not second.items
    assert second.total() == 0


def test_mutable_default_in_dataclass_is_forbidden():
    with pytest.raises(ValueError):
        @dataclass
        class BadCart:
            items: list = []


def test_default_factory_is_the_allowed_way():
    @dataclass
    class GoodCart:
        items: list = field(default_factory=list)

    assert GoodCart().items is not GoodCart().items


def test_empty_cart_and_free_item_boundaries():
    cart = Cart()
    assert cart.total() == 0
    cart.add("Подарунок", 0, 1)
    assert cart.total() == 0


@pytest.mark.parametrize("name, price, qty", [("", 1, 1), ("а", -1, 1),
                                              ("а", "1", 1), ("а", 1, 0),
                                              ("а", 1, -2), ("а", 1, 1.5)])
def test_invalid_item_raises_error(name, price, qty):
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add(name, price, qty)
    assert cart.items == []
