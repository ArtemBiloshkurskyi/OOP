from numbers import Real


def _ensure_quantity(qty):
    """Перевіряє, що кількість є додатним цілим числом."""
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError("Кількість має бути додатним цілим числом")


class Product:
    """Незмінний товар, на який лише посилаються рядки (агрегація)."""

    def __init__(self, name, price):
        """Створює товар; ціна має бути числом >= 0."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(price, Real) or price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        self._name = name.strip()
        self._price = price

    @property
    def price(self):
        """Повертає ціну товару (лише читання)."""
        return self._price

    def __eq__(self, other):
        """Порівнює товари за назвою та ціною."""
        if not isinstance(other, Product):
            return NotImplemented
        return (self._name, self._price) == (other._name, other._price)

    def __hash__(self):
        """Дозволяє використовувати товар як ключ словника."""
        return hash((self._name, self._price))


class OrderLine:
    """Рядок замовлення: незмінні товар і кількість (частина композиції)."""

    def __init__(self, product, qty):
        """Створює рядок; кількість має бути додатною."""
        _ensure_quantity(qty)
        self._product = product
        self._qty = qty

    @property
    def product(self):
        """Повертає товар рядка (лише читання)."""
        return self._product

    @property
    def quantity(self):
        """Повертає кількість (лише читання)."""
        return self._qty

    def subtotal(self):
        """Повертає вартість рядка."""
        return self._product.price * self._qty


class Order:
    """Композиція: замовлення саме створює свої рядки OrderLine."""

    def __init__(self):
        """Створює порожнє замовлення."""
        self._quantities = {}

    def add(self, product, qty):
        """Додає товар; однакові товари об'єднуються в один рядок."""
        if not isinstance(product, Product):
            raise TypeError("Очікується об'єкт Product")
        _ensure_quantity(qty)
        self._quantities[product] = self._quantities.get(product, 0) + qty

    def lines(self):
        """Повертає кортеж рядків замовлення (лише для читання)."""
        return tuple(OrderLine(product, qty)
                     for product, qty in self._quantities.items())

    def total(self):
        """Повертає загальну вартість замовлення."""
        return sum(line.subtotal() for line in self.lines())
