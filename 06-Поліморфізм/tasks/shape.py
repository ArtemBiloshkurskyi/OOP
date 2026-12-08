import math
from numbers import Real

PAIRS_OF_SIDES = 2


def _ensure_positive(*sizes):
    """Перевіряє, що всі розміри є додатними числами."""
    if not all(isinstance(size, Real) and size > 0 for size in sizes):
        raise ValueError("Розміри мають бути додатними числами")


class Shape:
    """Фігура зі спільним інтерфейсом area() і perimeter()."""

    def area(self):
        """Повертає площу фігури."""
        raise NotImplementedError("Нащадок має обчислити площу")

    def perimeter(self):
        """Повертає периметр фігури."""
        raise NotImplementedError("Нащадок має обчислити периметр")


class Circle(Shape):
    """Коло з радіусом."""

    def __init__(self, radius):
        """Створює коло; радіус має бути додатним."""
        _ensure_positive(radius)
        self.radius = radius

    def area(self):
        """Повертає площу кола."""
        return math.pi * self.radius * self.radius

    def perimeter(self):
        """Повертає довжину кола."""
        return math.tau * self.radius


class Rectangle(Shape):
    """Прямокутник із шириною та висотою."""

    def __init__(self, width, height):
        """Створює прямокутник; сторони мають бути додатними."""
        _ensure_positive(width, height)
        self.width = width
        self.height = height

    def area(self):
        """Повертає площу прямокутника."""
        return self.width * self.height

    def perimeter(self):
        """Повертає периметр прямокутника."""
        return PAIRS_OF_SIDES * (self.width + self.height)


class Triangle(Shape):
    """Трикутник із трьома сторонами."""

    def __init__(self, first, second, third):
        """Створює трикутник; сторони мають утворювати трикутник."""
        _ensure_positive(first, second, third)
        self.sides = (first, second, third)
        if max(self.sides) >= self.perimeter() - max(self.sides):
            raise ValueError("Сторони не утворюють трикутник")

    def area(self):
        """Повертає площу за формулою Герона."""
        half = self.perimeter() / PAIRS_OF_SIDES
        return math.sqrt(half * math.prod(half - side for side in self.sides))

    def perimeter(self):
        """Повертає периметр трикутника."""
        return sum(self.sides)
