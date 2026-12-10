from abc import ABC, abstractmethod


class Formatter(ABC):
    """Інтерфейс форматувальника звіту."""

    @abstractmethod
    def format(self, data):
        """Повертає текст звіту для ReportData."""


class TextFormatter(Formatter):
    """Звичайний текст."""

    def format(self, data):
        """Повертає два рядки: сума й середнє."""
        return f"Сума: {data.sum()}\nСереднє: {data.avg()}"


class CsvFormatter(Formatter):
    """CSV: заголовок і один рядок значень."""

    def format(self, data):
        """Повертає CSV-текст."""
        return f"sum,avg\n{data.sum()},{data.avg()}"
