from numbers import Real


class ReportData:
    """Лише дані й статистика: сума та середнє."""

    def __init__(self, values):
        """Створює дані; потрібен непорожній набір чисел."""
        numbers = list(values)
        if not numbers or not all(isinstance(n, Real) for n in numbers):
            raise ValueError("Потрібен непорожній набір чисел")
        self._values = numbers

    def sum(self):
        """Повертає суму."""
        return sum(self._values)

    def avg(self):
        """Повертає середнє арифметичне."""
        return sum(self._values) / len(self._values)


class Report:
    """Збирає звіт: бере дані, форматує, віддає зберігачу."""

    def __init__(self, data, formatter, saver):
        """Створює звіт з готових залежностей."""
        self._data = data
        self._formatter = formatter
        self._saver = saver

    def run(self):
        """Форматує дані, зберігає текст і повертає його."""
        text = self._formatter.format(self._data)
        self._saver.save(text)
        return text
