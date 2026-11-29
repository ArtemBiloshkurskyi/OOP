import math
from numbers import Real


class Vector:
    """Двовимірний вектор з арифметикою та скалярним добутком."""

    def __init__(self, x, y):
        if not isinstance(x, Real) or not isinstance(y, Real):
            raise ValueError("Координати мають бути числами")
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, Real):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return self.__mul__(scalar)

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def dot(self, other):
        """Повертає скалярний добуток з іншим вектором."""
        if not isinstance(other, Vector):
            raise TypeError("Очікується об'єкт класу Vector")
        return self.x * other.x + self.y * other.y
