import math
from abc import ABC, abstractmethod
from numbers import Real


def ensure_size(value, what):
    """Перевіряє, що розмір є додатним числом."""
    if not isinstance(value, Real) or value <= 0:
        raise ValueError(f"{what} має бути додатним числом")
    return value


class Shape(ABC):
    """Абстракція фігури: від неї залежить клієнтський код."""

    @abstractmethod
    def area(self):
        """Повертає площу."""


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        """Створює коло."""
        self._radius = ensure_size(radius, "Радіус")

    def area(self):
        """Повертає площу кола."""
        return math.pi * self._radius ** 2


class Rectangle(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self._width = ensure_size(width, "Ширина")
        self._height = ensure_size(height, "Висота")

    def area(self):
        """Повертає площу прямокутника."""
        return self._width * self._height


class Square(Shape):
    """Квадрат."""

    def __init__(self, side):
        """Створює квадрат."""
        self._side = ensure_size(side, "Сторона")

    def area(self):
        """Повертає площу квадрата."""
        return self._side ** 2
