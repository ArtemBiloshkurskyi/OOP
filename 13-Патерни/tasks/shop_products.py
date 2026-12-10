from numbers import Real

PERCENT = 100
BOOK_VAT = 7
ELECTRONICS_VAT = 20


class Product:
    """Товар; ставку ПДВ задає нащадок."""

    VAT_PERCENT = 0

    def __init__(self, name, price):
        """Створює товар з назвою й ціною без ПДВ."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(price, Real) or price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        self.name = name.strip()
        self._price = price

    def price_with_vat(self):
        """Повертає ціну з ПДВ."""
        return self._price * (PERCENT + self.VAT_PERCENT) / PERCENT


class Book(Product):
    """Книга: знижений ПДВ."""

    VAT_PERCENT = BOOK_VAT


class Electronics(Product):
    """Електроніка: підвищений ПДВ."""

    VAT_PERCENT = ELECTRONICS_VAT


class ProductFactory:
    """Factory (реєстр): створює товар за видом; нові види через register."""

    def __init__(self):
        """Створює фабрику з видами book і electronics."""
        self._kinds = {"book": Book, "electronics": Electronics}

    def register(self, kind, product_class):
        """Додає новий вид товару."""
        if not issubclass(product_class, Product):
            raise TypeError("Очікується підклас Product")
        self._kinds[kind] = product_class

    def create(self, kind, name, price):
        """Створює товар; невідомий вид кидає ValueError."""
        if kind not in self._kinds:
            raise ValueError(f"Невідомий вид товару: {kind!r}")
        return self._kinds[kind](name, price)
