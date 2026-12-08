from abc import ABC, abstractmethod


def _ensure_text(value):
    """Перевіряє, що значення є рядком."""
    if not isinstance(value, str):
        raise ValueError("Очікується рядок")


class Readable(ABC):
    """Інтерфейс «можна прочитати»."""

    @abstractmethod
    def read(self):
        """Повертає вміст у вигляді рядка."""


class Writable(ABC):
    """Інтерфейс «можна записати»."""

    @abstractmethod
    def write(self, text):
        """Дописує text у кінець."""


class MemoryFile(Readable, Writable):
    """Файл у пам'яті: його можна і читати, і записувати."""

    def __init__(self, content=""):
        """Створює файл із початковим вмістом."""
        _ensure_text(content)
        self._content = content

    def read(self):
        """Повертає вміст файлу."""
        return self._content

    def write(self, text):
        """Дописує текст у кінець файлу."""
        _ensure_text(text)
        self._content += text


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, content=""):
        """Створює файл із вмістом."""
        _ensure_text(content)
        self._content = content

    def read(self):
        """Повертає вміст файлу."""
        return self._content


def copy(src, dst):
    """Копіює вміст src у dst і повертає кількість символів."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело має бути Readable")
    if not isinstance(dst, Writable):
        raise TypeError("Ціль має бути Writable")
    text = src.read()
    dst.write(text)
    return len(text)


def demo():
    """Показує копіювання між різними реалізаціями інтерфейсів."""
    source = ReadOnlyFile("Привіт")
    target = MemoryFile("> ")
    print("Скопійовано:", copy(source, target), repr(target.read()))
    try:
        copy(target, source)
    except TypeError as error:
        print("Помилка:", error)
    try:
        Readable()
    except TypeError as error:
        print("Readable() заборонено:", error)


if __name__ == "__main__":
    demo()
