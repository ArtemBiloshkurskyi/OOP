from numbers import Real

SPEC_PARTS = 3


class Part:
    """Деталь комп'ютера: назва, характеристика, ціна (частина композиції)."""

    LABEL = "Деталь"

    def __init__(self, name, characteristic, price):
        """Створює деталь; ціна має бути числом >= 0."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(price, Real) or price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        self._name = name.strip()
        self._characteristic = characteristic
        self._price = price

    @property
    def price(self):
        """Повертає ціну деталі (лише читання)."""
        return self._price

    def spec(self):
        """Повертає рядок із типом, назвою та характеристикою."""
        return f"{self.LABEL}: {self._name}, {self._characteristic}"


class CPU(Part):
    """Процесор (частина композиції Computer)."""

    LABEL = "CPU"


class RAM(Part):
    """Оперативна пам'ять (частина композиції Computer)."""

    LABEL = "RAM"


class Disk(Part):
    """Диск (частина композиції Computer)."""

    LABEL = "Disk"


class Computer:
    """Композиція: комп'ютер сам створює CPU, RAM і Disk зі специфікацій."""

    def __init__(self, cpu, ram, disk):
        """Створює деталі зі специфікацій (назва, характеристика, ціна)."""
        self._parts = (CPU(*self._checked(cpu)),
                       RAM(*self._checked(ram)),
                       Disk(*self._checked(disk)))

    def total_price(self):
        """Повертає сумарну ціну всіх деталей."""
        return sum(part.price for part in self._parts)

    def spec(self):
        """Повертає специфікацію: по рядку на кожну деталь."""
        return "\n".join(part.spec() for part in self._parts)

    @staticmethod
    def _checked(spec):
        """Перевіряє специфікацію й повертає її копію у вигляді кортежу."""
        if not isinstance(spec, (tuple, list)) or len(spec) != SPEC_PARTS:
            raise ValueError("Специфікація: (назва, характеристика, ціна)")
        return tuple(spec)
