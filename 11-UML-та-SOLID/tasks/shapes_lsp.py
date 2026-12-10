from abc import ABC, abstractmethod
from numbers import Real

STRETCH_WIDTH = 5
STRETCH_HEIGHT = 4


def _ensure_size(value, what):
    """Перевіряє, що розмір є додатним числом."""
    if not isinstance(value, Real) or value <= 0:
        raise ValueError(f"{what} має бути додатним числом")
    return value


class Shape(ABC):
    """Незмінна фігура з площею."""

    @abstractmethod
    def area(self):
        """Повертає площу."""


class Rectangle(Shape):
    """Прямокутник; незмінний, тому змінює розмір лише через resized."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self._width = _ensure_size(width, "Ширина")
        self._height = _ensure_size(height, "Висота")

    def area(self):
        """Повертає площу."""
        return self._width * self._height

    def resized(self, width, height):
        """Повертає новий прямокутник з іншими сторонами."""
        return Rectangle(width, height)


class Square(Shape):
    """Квадрат: окрема фігура, а не нащадок Rectangle."""

    def __init__(self, side):
        """Створює квадрат."""
        self._side = _ensure_size(side, "Сторона")

    def area(self):
        """Повертає площу."""
        return self._side * self._side


def stretch(rect):
    """Повертає прямокутник 5 на 4 (площа 20); вхід не змінюється."""
    return rect.resized(STRETCH_WIDTH, STRETCH_HEIGHT)


def total_area(shapes):
    """Повертає суму площ будь-яких фігур."""
    return sum(shape.area() for shape in shapes)
