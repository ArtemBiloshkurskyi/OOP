from numbers import Real


class Polynomial:
    """Многочлен a0 + a1*x + a2*x^2 + ... із коефіцієнтами від a0."""

    def __init__(self, coefficients):
        try:
            coeffs = list(coefficients)
        except TypeError as error:
            raise ValueError("Коефіцієнти мають бути набором чисел") from error
        if not coeffs or not all(isinstance(c, Real) for c in coeffs):
            raise ValueError("Потрібен непорожній набір числових коефіцієнтів")
        while len(coeffs) > 1 and coeffs[-1] == 0:
            coeffs.pop()
        self._coeffs = tuple(coeffs)

    @property
    def degree(self):
        """Повертає степінь многочлена (для нуля це 0)."""
        return len(self._coeffs) - 1

    def __repr__(self):
        return f"Polynomial({list(self._coeffs)!r})"

    def __str__(self):
        terms = [(p, c) for p, c in enumerate(self._coeffs) if c != 0]
        if not terms:
            return "0"
        text = self._term(terms[0][1], terms[0][0])
        for power, coeff in terms[1:]:
            sign = "-" if coeff < 0 else "+"
            text += f" {sign} {self._term(abs(coeff), power)}"
        return text

    def __call__(self, x):
        if not isinstance(x, Real):
            raise ValueError("x має бути числом")
        result = 0
        for coeff in reversed(self._coeffs):
            result = result * x + coeff
        return result

    def __add__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        size = max(len(self._coeffs), len(other._coeffs))
        return Polynomial([left + right for left, right in
                           zip(self._padded(size), other._padded(size))])

    def __radd__(self, other):
        return self.__add__(other)

    def __mul__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        result = [0] * (len(self._coeffs) + len(other._coeffs) - 1)
        for i, left in enumerate(self._coeffs):
            for j, right in enumerate(other._coeffs):
                result[i + j] += left * right
        return Polynomial(result)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __eq__(self, other):
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return self._coeffs == other._coeffs

    def __hash__(self):
        return hash(self._coeffs)

    def _padded(self, size):
        """Доповнює коефіцієнти нулями до потрібної довжини."""
        return self._coeffs + (0,) * (size - len(self._coeffs))

    @staticmethod
    def _term(coeff, power):
        """Записує один доданок: 2x^2, x, -x або просто число."""
        if power == 0:
            return str(coeff)
        body = "x" if power == 1 else f"x^{power}"
        if coeff == 1:
            return body
        return "-" + body if coeff == -1 else f"{coeff}{body}"

    @staticmethod
    def _coerce(value):
        """Перетворює число на Polynomial або повертає None."""
        if isinstance(value, Polynomial):
            return value
        if isinstance(value, Real):
            return Polynomial([value])
        return None
