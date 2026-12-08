from contextlib import contextmanager


def _ensure_valid(name, log):
    """Перевіряє назву ресурсу та журнал подій."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Назва ресурсу не може бути порожньою")
    if not isinstance(log, list):
        raise ValueError("Журнал має бути списком")


class Resource:
    """Ресурс як менеджер контексту: пише відкриття й закриття в журнал."""

    def __init__(self, name, log):
        """Створює ресурс; події додаються до списку log."""
        _ensure_valid(name, log)
        self._name = name
        self._log = log

    def __enter__(self):
        """Відкриває ресурс і повертає його."""
        self._log.append(f"open {self._name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Закриває ресурс завжди, навіть при помилці; виняток не гасить."""
        self._log.append(f"close {self._name}")
        return False


@contextmanager
def opened(name, log):
    """Те саме через @contextmanager: відкриває й гарантовано закриває."""
    _ensure_valid(name, log)
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")
