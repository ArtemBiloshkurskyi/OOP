from abc import ABC, abstractmethod

DEFAULT_DOCUMENT = "Тестова сторінка"


class Printer(ABC):
    """Уміє друкувати."""

    @abstractmethod
    def print(self, document):
        """Друкує документ і повертає звіт."""


class Scanner(ABC):
    """Уміє сканувати."""

    @abstractmethod
    def scan(self):
        """Сканує й повертає результат."""


class FaxSender(ABC):
    """Уміє надсилати факс."""

    @abstractmethod
    def fax(self, number, document):
        """Надсилає факс і повертає звіт."""


class OldPrinter(Printer):
    """Старий принтер: лише друк."""

    def print(self, document):
        """Друкує документ."""
        return f"Друк: {document}"


class MultiFunction(Printer, Scanner, FaxSender):
    """Багатофункціональний пристрій: друк, скан і факс."""

    def print(self, document):
        """Друкує документ."""
        return f"Друк: {document}"

    def scan(self):
        """Сканує сторінку."""
        return "Скан готовий"

    def fax(self, number, document):
        """Надсилає факс на номер."""
        return f"Факс {number}: {document}"


def run_print_job(printer, document=DEFAULT_DOCUMENT):
    """Друкує документ; потрібен лише Printer, інше не потрібне."""
    if not isinstance(printer, Printer):
        raise TypeError("Очікується об'єкт Printer")
    return printer.print(document)
