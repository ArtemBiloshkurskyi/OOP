MIN_PORT = 1
MAX_PORT = 65535


class ConfigError(Exception):
    """Помилка конфігурації; зберігає ключ, до якого вона належить."""

    def __init__(self, message, key=None):
        """Запам'ятовує повідомлення та ключ конфігурації."""
        super().__init__(message)
        self.key = key


def load_port(config):
    """Повертає порт із конфігурації або кидає ConfigError."""
    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("У конфігурації немає ключа port", "port") from error
    except ValueError as error:
        raise ConfigError("Порт не є цілим числом", "port") from error
    if not MIN_PORT <= port <= MAX_PORT:
        raise ConfigError(f"Порт поза діапазоном 1..65535: {port}", "port")
    return port
