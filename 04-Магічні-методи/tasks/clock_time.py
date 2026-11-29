from functools import total_ordering

SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 3600


@total_ordering
class Time:
    """Проміжок часу в годинах, хвилинах і секундах з нормалізацією."""

    def __init__(self, hours=0, minutes=0, seconds=0):
        parts = (hours, minutes, seconds)
        if not all(isinstance(p, int) and p >= 0 for p in parts):
            raise ValueError("Час має складатися з цілих чисел >= 0")
        self._total = (hours * SECONDS_PER_HOUR
                       + minutes * SECONDS_PER_MINUTE + seconds)

    @property
    def hours(self):
        """Повертає кількість повних годин."""
        return self._total // SECONDS_PER_HOUR

    @property
    def minutes(self):
        """Повертає хвилини (0-59) після відрахування годин."""
        return self._total % SECONDS_PER_HOUR // SECONDS_PER_MINUTE

    @property
    def seconds(self):
        """Повертає секунди (0-59) після відрахування хвилин."""
        return self._total % SECONDS_PER_MINUTE

    def __repr__(self):
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return Time(seconds=self._total + other._total)

    def __sub__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        if other._total > self._total:
            raise ValueError("Час не може бути меншим за нуль")
        return Time(seconds=self._total - other._total)

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self):
        return hash(self._total)
