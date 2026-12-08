import math
from abc import ABC, abstractmethod
from numbers import Real

PAIRS_OF_SIDES = 2


def _ensure_positive(*sizes):
    """Перевіряє, що всі розміри є додатними числами."""
    if not all(isinstance(size, Real) and size > 0 for size in sizes):
        raise ValueError("Розміри мають бути додатними числами")


class Shape(ABC):
    """Абстрактна фігура: area() і perimeter() обов'язкові для нащадків."""

    @abstractmethod
    def area(self):
        """Повертає площу фігури."""

    @abstractmethod
    def perimeter(self):
        """Повертає периметр фігури."""

    def describe(self):
        """Повертає назву класу, площу та периметр (звичайний метод)."""
        return (f"{self.__class__.__name__}: площа {self.area():.2f}, "
                f"периметр {self.perimeter():.2f}")


class Rect(Shape):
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


def demo():
    """Показує роботу з різними реалізаціями та заборону Shape()."""
    for shape in (Rect(3, 4), Circle(1)):
        print(shape.describe())
    try:
        Shape()
    except TypeError as error:
        print("Shape() заборонено:", error)


if __name__ == "__main__":
    demo()
