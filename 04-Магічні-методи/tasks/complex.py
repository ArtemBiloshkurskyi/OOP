import math
from numbers import Real


class Complex:
    """Комплексне число a + bi з підтримкою операцій із дійсними числами."""

    def __init__(self, real, imag=0):
        if not isinstance(real, Real) or not isinstance(imag, Real):
            raise ValueError("Частини числа мають бути дійсними числами")
        self._real = real
        self._imag = imag

    @property
    def real(self):
        """Повертає дійсну частину."""
        return self._real

    @property
    def imag(self):
        """Повертає уявну частину."""
        return self._imag

    def __repr__(self):
        return f"Complex({self._real!r}, {self._imag!r})"

    def __str__(self):
        return f"{self._real}{self._imag:+}i"

    def __add__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return Complex(self._real + other._real, self._imag + other._imag)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return Complex(self._real - other._real, self._imag - other._imag)

    def __rsub__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return other - self

    def __mul__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return Complex(
            self._real * other._real - self._imag * other._imag,
            self._real * other._imag + self._imag * other._real)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __abs__(self):
        return math.hypot(self._real, self._imag)

    def __eq__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return self._real == other._real and self._imag == other._imag

    def __hash__(self):
        return hash(complex(self._real, self._imag))

    def conjugate(self):
        """Повертає спряжене число (a - bi)."""
        return Complex(self._real, -self._imag)

    @staticmethod
    def _coerce(value):
        """Перетворює число на Complex або повертає None."""
        if isinstance(value, Complex):
            return value
        if isinstance(value, Real):
            return Complex(value)
        return None
