from numbers import Real

PERCENT = 100
MIN_DISCOUNT = 0


class Product:
    """GRASP Information Expert: товар знає свою ціну, тому сам її множить."""

    def __init__(self, name, price):
        """Створює товар; ціна має бути числом >= 0."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(price, Real) or price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        self._name = name.strip()
        self._price = price

    def price_for(self, qty):
        """Повертає вартість qty одиниць товару."""
        return self._price * qty

    def __repr__(self):
        """Повертає зрозумілий запис товару."""
        return f"Product({self._name!r}, {self._price})"


class OrderLine:
    """GRASP Information Expert: рядок знає товар і кількість."""

    def __init__(self, product, qty):
        """Створює рядок; кількість має бути додатним цілим."""
        if not isinstance(product, Product):
            raise TypeError("Очікується об'єкт Product")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")
        self._product = product
        self._qty = qty

    def subtotal(self):
        """Повертає вартість рядка."""
        return self._product.price_for(self._qty)


class Order:
    """GRASP Information Expert: замовлення знає рядки й знижку."""

    def __init__(self, discount_pct=MIN_DISCOUNT):
        """Створює замовлення; знижка має бути від 0 до 100 відсотків."""
        if not isinstance(discount_pct, Real) or not (
                MIN_DISCOUNT <= discount_pct <= PERCENT):
            raise ValueError("Знижка має бути від 0 до 100")
        self._discount_pct = discount_pct
        self._lines = []

    def add(self, product, qty):
        """Додає рядок до замовлення."""
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Повертає суму рядків зі знижкою."""
        gross = sum(line.subtotal() for line in self._lines)
        return gross * (PERCENT - self._discount_pct) / PERCENT
