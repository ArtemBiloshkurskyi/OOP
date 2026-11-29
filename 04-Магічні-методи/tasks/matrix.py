from numbers import Real

INDEX_PARTS = 2


class Matrix:
    """Матриця чисел з арифметикою та індексацією m[i, j]."""

    def __init__(self, rows):
        self._rows = self._validated(rows)

    @property
    def shape(self):
        """Повертає пару (кількість рядків, кількість стовпців)."""
        return len(self._rows), len(self._rows[0])

    def __getitem__(self, key):
        if not isinstance(key, tuple) or len(key) != INDEX_PARTS:
            raise TypeError("Індекс має вигляд m[i, j]")
        row, column = key
        return self._rows[row][column]

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Розміри матриць мають збігатися")
        return Matrix([[left + right for left, right in zip(a_row, b_row)]
                       for a_row, b_row in zip(self._rows, other._rows)])

    def __mul__(self, other):
        if isinstance(other, Real):
            return Matrix([[item * other for item in row]
                           for row in self._rows])
        if isinstance(other, Matrix):
            return self._product(other)
        return NotImplemented

    def __rmul__(self, scalar):
        if not isinstance(scalar, Real):
            return NotImplemented
        return self.__mul__(scalar)

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._rows == other._rows

    def __repr__(self):
        return f"Matrix({[list(row) for row in self._rows]!r})"

    def __str__(self):
        return "\n".join(" ".join(str(item) for item in row)
                         for row in self._rows)

    def _product(self, other):
        """Множить дві матриці за правилом «рядок на стовпець»."""
        if self.shape[1] != other.shape[0]:
            raise ValueError("Розміри матриць не підходять для множення")
        columns = list(zip(*other._rows))
        return Matrix([[sum(x * y for x, y in zip(row, column))
                        for column in columns] for row in self._rows])

    @staticmethod
    def _validated(rows):
        """Повертає рядки як кортеж кортежів або кидає ValueError."""
        try:
            table = tuple(tuple(row) for row in rows)
        except TypeError as error:
            raise ValueError("Матриця має бути списком рядків") from error
        if not table or not table[0]:
            raise ValueError("Матриця не може бути порожньою")
        if any(len(row) != len(table[0]) for row in table):
            raise ValueError("Усі рядки мають бути однакової довжини")
        if not all(isinstance(i, Real) for row in table for i in row):
            raise ValueError("Елементи матриці мають бути числами")
        return table
