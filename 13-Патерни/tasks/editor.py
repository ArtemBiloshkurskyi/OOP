class TextEditor:
    """Отримувач команд: зберігає текст і вміє вставляти та видаляти."""

    def __init__(self, text=""):
        """Створює редактор з початковим текстом."""
        self._text = text

    @property
    def text(self):
        """Повертає поточний текст."""
        return self._text

    def insert(self, pos, text):
        """Вставляє текст у позицію pos."""
        if not 0 <= pos <= len(self._text):
            raise ValueError("Позиція поза межами тексту")
        self._text = self._text[:pos] + text + self._text[pos:]

    def delete(self, pos, length):
        """Видаляє length символів з pos і повертає видалене."""
        if pos < 0 or length < 0 or pos + length > len(self._text):
            raise ValueError("Діапазон поза межами тексту")
        removed = self._text[pos:pos + length]
        self._text = self._text[:pos] + self._text[pos + length:]
        return removed
