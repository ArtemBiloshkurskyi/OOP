from abc import ABC, abstractmethod

FAHRENHEIT_OFFSET = 32
FAHRENHEIT_TO_CELSIUS = 5 / 9
DEFAULT_LEVEL = "INFO"


class TemperatureSensor(ABC):
    """Цільовий інтерфейс датчика: градуси Цельсія."""

    @abstractmethod
    def celsius(self):
        """Повертає температуру в градусах Цельсія."""


class Logger(ABC):
    """Цільовий інтерфейс журналу."""

    @abstractmethod
    def log(self, msg):
        """Записує повідомлення."""


class SensorAdapter(TemperatureSensor):
    """Adapter: подає LegacySensor як TemperatureSensor."""

    def __init__(self, legacy_sensor):
        """Приймає сторонній датчик."""
        self._legacy = legacy_sensor

    def celsius(self):
        """Переводить Фаренгейти у Цельсії."""
        fahrenheit = self._legacy.read_fahrenheit()
        return (fahrenheit - FAHRENHEIT_OFFSET) * FAHRENHEIT_TO_CELSIUS


class LoggerAdapter(Logger):
    """Adapter: подає OldLogger як Logger."""

    def __init__(self, old_logger):
        """Приймає сторонній журнал."""
        self._old = old_logger

    def log(self, msg):
        """Записує повідомлення з рівнем за замовчуванням."""
        self._old.write_line(DEFAULT_LEVEL, msg)


def report_temperature(sensor, logger):
    """Клієнтський код: знає лише інтерфейси, а не сторонні класи."""
    logger.log(f"Температура: {sensor.celsius():.1f} C")
