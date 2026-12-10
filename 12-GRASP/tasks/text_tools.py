import re

SEPARATOR = "-"


class TextTools:
    """GRASP High Cohesion: працює лише з одним текстовим рядком."""

    def __init__(self, text):
        """Створює інструмент для рядка."""
        if not isinstance(text, str):
            raise ValueError("Текст має бути рядком")
        self._text = text

    def slugify(self):
        """Повертає рядок для адреси: малі літери, слова через дефіс."""
        slug = re.sub(r"\W+", SEPARATOR, self._text.lower())
        return slug.strip(SEPARATOR)

    def word_count(self):
        """Повертає кількість слів."""
        return len(self._text.split())
