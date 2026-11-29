from functools import total_ordering

VERSION_PARTS = 3
SEPARATOR = "."


@total_ordering
class Version:
    """Версія у форматі 1.2.10; порівнюється за числовими компонентами."""

    def __init__(self, text):
        if not isinstance(text, str):
            raise ValueError("Версія має бути рядком")
        parts = text.split(SEPARATOR)
        if len(parts) != VERSION_PARTS or not all(
                part.isascii() and part.isdigit() for part in parts):
            raise ValueError("Очікується формат 1.2.10")
        self._parts = tuple(int(part) for part in parts)

    def __repr__(self):
        return f"Version({str(self)!r})"

    def __str__(self):
        return SEPARATOR.join(str(part) for part in self._parts)

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self._parts == other._parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self._parts < other._parts

    def __hash__(self):
        return hash(self._parts)
