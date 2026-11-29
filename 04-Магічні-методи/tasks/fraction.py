import math
from functools import total_ordering


@total_ordering
class Fraction:
    """Звичайний дріб, що автоматично скорочується."""

    def __init__(self, numerator, denominator=1):
        parts = (numerator, denominator)
        if not all(isinstance(part, int) for part in parts):
            raise ValueError("Чисельник і знаменник мають бути цілими")
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        divisor = math.gcd(numerator, denominator)
        if denominator < 0:
            divisor = -divisor
        self._numerator = numerator // divisor
        self._denominator = denominator // divisor

    @property
    def numerator(self):
        """Повертає чисельник скороченого дробу."""
        return self._numerator

    @property
    def denominator(self):
        """Повертає знаменник скороченого дробу (завжди додатний)."""
        return self._denominator

    def __repr__(self):
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self):
        if self._denominator == 1:
            return str(self._numerator)
        return f"{self._numerator}/{self._denominator}"

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self._numerator * other._denominator
            + other._numerator * self._denominator,
            self._denominator * other._denominator)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self._numerator * other._denominator
            - other._numerator * self._denominator,
            self._denominator * other._denominator)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._numerator,
                        self._denominator * other._denominator)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        if other._numerator == 0:
            raise ZeroDivisionError("Ділення на нульовий дріб")
        return Fraction(self._numerator * other._denominator,
                        self._denominator * other._numerator)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return (self._numerator == other._numerator
                and self._denominator == other._denominator)

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return (self._numerator * other._denominator
                < other._numerator * self._denominator)

    def __hash__(self):
        return hash((self._numerator, self._denominator))

    def __float__(self):
        return self._numerator / self._denominator
