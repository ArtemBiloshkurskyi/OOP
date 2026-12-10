import pytest

from history import History
from shop_cart import Cart, CartListener, CartLog
from shop_commands import AddItemCommand, RemoveItemCommand
from shop_pricing import GiftWrap, NoDiscount, PercentDiscount
from shop_products import Book, Electronics, Product, ProductFactory


def test_factory_creates_products_with_different_vat():
    factory = ProductFactory()
    book = factory.create("book", "Кобзар", 100)
    phone = factory.create("electronics", "Телефон", 100)
    assert isinstance(book, Book) and isinstance(phone, Electronics)
    assert book.price_with_vat() == pytest.approx(107)
    assert phone.price_with_vat() == pytest.approx(120)


def test_factory_unknown_kind_and_new_kind():
    factory = ProductFactory()
    with pytest.raises(ValueError):
        factory.create("food", "Хліб", 10)

    class Food(Product):
        VAT_PERCENT = 0

    factory.register("food", Food)
    assert factory.create("food", "Хліб", 10).price_with_vat() == 10


def test_cart_notifies_listeners():
    cart, log = Cart(), CartLog()
    cart.subscribe(log)
    book = Book("Кобзар", 100)
    cart.add(book)
    cart.remove(book)
    assert log.events() == ("added: Кобзар", "removed: Кобзар")


def test_cart_accepts_any_listener():
    class Counter(CartListener):
        count = 0

        def on_change(self, event, product):
            self.count += 1

    cart, counter = Cart(), Counter()
    cart.subscribe(counter)
    cart.add(Book("a", 1))
    assert counter.count == 1


def test_remove_missing_product():
    with pytest.raises(ValueError):
        Cart().remove(Book("a", 1))


def test_discount_strategies_and_gift_wrap():
    cart = Cart()
    cart.add(Book("Кобзар", 100))
    cart.add(Electronics("Телефон", 100))
    assert cart.total(NoDiscount()) == pytest.approx(227)
    assert cart.total(PercentDiscount(10)) == pytest.approx(204.3)
    assert cart.total(GiftWrap(PercentDiscount(10))) == pytest.approx(224.3)
    assert cart.total(GiftWrap(NoDiscount())) == pytest.approx(247)


def test_discount_boundaries_and_errors():
    assert PercentDiscount(0).apply(100) == 100
    assert PercentDiscount(100).apply(100) == 0
    with pytest.raises(ValueError):
        PercentDiscount(101)
    with pytest.raises(TypeError):
        GiftWrap("знижка")


def test_empty_cart_total():
    assert Cart().total(NoDiscount()) == 0


def test_history_add_remove_undo():
    cart = Cart()
    history = History(cart)
    book = Book("Кобзар", 100)
    history.execute(AddItemCommand(book))
    assert cart.items() == (book,)
    history.execute(RemoveItemCommand(book))
    assert cart.items() == ()
    history.undo()
    assert cart.items() == (book,)
    history.undo()
    assert cart.items() == ()


@pytest.mark.parametrize("name, price", [("", 1), ("a", -1), ("a", "1")])
def test_invalid_product(name, price):
    with pytest.raises(ValueError):
        Product(name, price)
