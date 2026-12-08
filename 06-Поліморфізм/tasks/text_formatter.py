import re

CENSOR_CHAR = "*"


class TextFormatter:
    """Форматувальник тексту зі спільним методом format(s)."""

    def format(self, text):
        """Перевіряє текст і повертає відформатований результат."""
        if not isinstance(text, str):
            raise ValueError("Текст має бути рядком")
        return self._apply(text)

    def _apply(self, text):
        """Перетворює текст; кожен форматувальник робить це по-своєму."""
        raise NotImplementedError("Нащадок має реалізувати _apply")


class UpperFormatter(TextFormatter):
    """Робить усі літери великими."""

    def _apply(self, text):
        """Повертає текст великими літерами."""
        return text.upper()


class ReverseFormatter(TextFormatter):
    """Розгортає текст задом наперед."""

    def _apply(self, text):
        """Повертає текст у зворотному порядку."""
        return text[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли по краях."""

    def _apply(self, text):
        """Повертає текст без пробілів по краях."""
        return text.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками."""

    def __init__(self, words):
        """Створює цензора; слова не можуть бути порожніми."""
        if not isinstance(words, (list, tuple)) or not all(
                isinstance(word, str) and word for word in words):
            raise ValueError("Очікується список непорожніх слів")
        self._words = list(words)

    def _apply(self, text):
        """Замінює кожне заборонене слово (без урахування регістру)."""
        for word in self._words:
            stars = CENSOR_CHAR * len(word)
            text = re.sub(re.escape(word), stars, text, flags=re.IGNORECASE)
        return text


class Pipeline(TextFormatter):
    """Послідовно застосовує список форматувальників."""

    def __init__(self, formatters):
        """Створює конвеєр із форматувальників зі спільним інтерфейсом."""
        if not all(callable(getattr(f, "format", None)) for f in formatters):
            raise ValueError("Кожен елемент має мати метод format()")
        self._formatters = list(formatters)

    def _apply(self, text):
        """Пропускає текст через усі форматувальники по черзі."""
        for formatter in self._formatters:
            text = formatter.format(text)
        return text


def demo():
    """Показує список різних форматувальників і конвеєр."""
    text = "  Hello Bad World  "
    formatters = [UpperFormatter(), ReverseFormatter(), TrimFormatter(),
                  CensorFormatter(["bad"])]
    for formatter in formatters:
        print(formatter.__class__.__name__, repr(formatter.format(text)))
    print(Pipeline(formatters).format(text))


if __name__ == "__main__":
    demo()
