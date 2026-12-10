import pytest

from order import Order, OrderLine, Product


def test_line_subtotal():
    line = OrderLine(Product("Хліб", 20), 3)
    assert line.subtotal() == 60
    assert OrderLine(Product("Сіль", 5.5), 2).subtotal() == 11


def test_order_total_without_discount():
    order = Order()
    order.add(Product("Хліб", 20), 3)
    order.add(Product("Молоко", 30), 1)
    assert order.total() == 90
    assert Order().total() == 0


def test_order_total_with_discount():
    order = Order(discount_pct=10)
    order.add(Product("Хліб", 100), 2)
    assert order.total() == 180
    full = Order(discount_pct=100)
    full.add(Product("Хліб", 100), 1)
    assert full.total() == 0


@pytest.mark.parametrize("name, price", [("", 1), ("  ", 1), ("a", -1),
                                         ("a", "5"), (5, 1)])
def test_product_invalid(name, price):
    with pytest.raises(ValueError):
        Product(name, price)


@pytest.mark.parametrize("qty", [0, -1, 1.5, "2"])
def test_line_invalid_qty(qty):
    with pytest.raises(ValueError):
        OrderLine(Product("a", 1), qty)


def test_line_requires_product():
    with pytest.raises(TypeError):
        OrderLine("товар", 1)


@pytest.mark.parametrize("discount", [-1, 101, "10"])
def test_order_invalid_discount(discount):
    with pytest.raises(ValueError):
        Order(discount)


def test_product_repr():
    assert "Хліб" in repr(Product("Хліб", 20))
