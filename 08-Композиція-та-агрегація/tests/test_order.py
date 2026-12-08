import pytest

from order import Order, OrderLine, Product


def test_add_merges_equal_products():
    order = Order()
    order.add(Product("Хліб", 40), 2)
    order.add(Product("Хліб", 40), 3)
    lines = order.lines()
    assert len(lines) == 1
    assert lines[0].quantity == 5


def test_total_sums_all_lines():
    order = Order()
    order.add(Product("Хліб", 40), 2)
    order.add(Product("Молоко", 30.5), 2)
    assert order.total() == 141


def test_different_prices_are_different_products():
    order = Order()
    order.add(Product("Хліб", 40), 1)
    order.add(Product("Хліб", 45), 1)
    assert len(order.lines()) == 2


def test_lines_is_read_only_tuple_of_immutable_lines():
    order = Order()
    order.add(Product("Хліб", 40), 2)
    lines = order.lines()
    assert isinstance(lines, tuple)
    assert isinstance(lines[0], OrderLine)
    with pytest.raises(AttributeError):
        lines[0].quantity = 100
    with pytest.raises(TypeError):
        lines[0] = None
    assert order.lines()[0].quantity == 2


def test_empty_order_boundaries():
    order = Order()
    assert order.lines() == ()
    assert order.total() == 0


def test_free_product_is_allowed():
    order = Order()
    order.add(Product("Подарунок", 0), 1)
    assert order.total() == 0


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2", None])
def test_invalid_quantity_raises_error(qty):
    with pytest.raises(ValueError):
        Order().add(Product("Хліб", 40), qty)


def test_invalid_product_and_price_raise_errors():
    with pytest.raises(TypeError):
        Order().add("Хліб", 1)
    with pytest.raises(ValueError):
        Product("", 10)
    with pytest.raises(ValueError):
        Product("Хліб", -1)
