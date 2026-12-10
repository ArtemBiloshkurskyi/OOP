class LegacySensor:
    """Сторонній клас (заглушка): віддає температуру у Фаренгейтах."""

    def __init__(self, fahrenheit):
        """Запам'ятовує показ датчика."""
        self._fahrenheit = fahrenheit

    def read_fahrenheit(self):
        """Повертає температуру у градусах Фаренгейта."""
        return self._fahrenheit


class OldLogger:
    """Сторонній клас (заглушка): пише рядки з рівнем і текстом."""

    def __init__(self):
        """Створює порожній журнал."""
        self._lines = []

    def write_line(self, level, text):
        """Додає рядок у журнал."""
        self._lines.append(f"[{level}] {text}")

    def lines(self):
        """Повертає кортеж записаних рядків."""
        return tuple(self._lines)
