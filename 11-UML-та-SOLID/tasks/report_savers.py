from abc import ABC, abstractmethod


class Saver(ABC):
    """Інтерфейс зберігача тексту."""

    @abstractmethod
    def save(self, text):
        """Зберігає текст."""


class FileSaver(Saver):
    """Записує текст у файл."""

    def __init__(self, path):
        """Запам'ятовує шлях до файлу."""
        self._path = path

    def save(self, text):
        """Записує текст у файл у кодуванні UTF-8."""
        with open(self._path, "w", encoding="utf-8") as file:
            file.write(text)


class MemorySaver(Saver):
    """Зберігає тексти в пам'яті (для тестів)."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._texts = []

    def save(self, text):
        """Додає текст до сховища."""
        self._texts.append(text)

    def texts(self):
        """Повертає кортеж збережених текстів."""
        return tuple(self._texts)
