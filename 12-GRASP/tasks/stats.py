from numbers import Real


class Stats:
    """GRASP High Cohesion: рахує статистику над одним набором чисел."""

    def __init__(self, values):
        """Створює статистику; потрібен непорожній набір чисел."""
        numbers = list(values)
        if not numbers or not all(isinstance(n, Real) for n in numbers):
            raise ValueError("Потрібен непорожній набір чисел")
        self._values = sorted(numbers)

    def mean(self):
        """Повертає середнє арифметичне."""
        return sum(self._values) / len(self._values)

    def median(self):
        """Повертає медіану."""
        middle = len(self._values) // 2
        if len(self._values) % 2:
            return self._values[middle]
        return (self._values[middle - 1] + self._values[middle]) / 2
