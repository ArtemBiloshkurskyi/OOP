LEAP_CYCLE = 4
CENTURY = 100
LEAP_CENTURY_CYCLE = 400
FEBRUARY = 2
MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
LEAP_FEBRUARY_DAYS = 29


class Calendar:
    """GRASP High Cohesion: відповідає лише за дати одного року."""

    def __init__(self, year):
        """Створює календар для року."""
        if not isinstance(year, int) or year <= 0:
            raise ValueError("Рік має бути додатним цілим числом")
        self._year = year

    def is_leap(self):
        """Повертає True, якщо рік високосний."""
        return (self._year % LEAP_CYCLE == 0
                and (self._year % CENTURY != 0
                     or self._year % LEAP_CENTURY_CYCLE == 0))

    def days_in_month(self, month):
        """Повертає кількість днів у місяці (1-12)."""
        if not isinstance(month, int) or not 1 <= month <= len(MONTH_DAYS):
            raise ValueError("Місяць має бути від 1 до 12")
        if month == FEBRUARY and self.is_leap():
            return LEAP_FEBRUARY_DAYS
        return MONTH_DAYS[month - 1]
