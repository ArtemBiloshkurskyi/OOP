from abc import ABC, abstractmethod


class Command(ABC):
    """Абстракція команди: від неї залежить History."""

    @abstractmethod
    def execute(self, target):
        """Виконує команду над отримувачем."""

    @abstractmethod
    def undo(self, target):
        """Скасовує команду над отримувачем."""


class InsertCommand(Command):
    """Command: вставка тексту в редактор."""

    def __init__(self, pos, text):
        """Запам'ятовує позицію й текст."""
        self._pos = pos
        self._text = text

    def execute(self, editor):
        """Вставляє текст."""
        editor.insert(self._pos, self._text)

    def undo(self, editor):
        """Видаляє вставлений текст."""
        editor.delete(self._pos, len(self._text))


class DeleteCommand(Command):
    """Command: видалення тексту з редактора."""

    def __init__(self, pos, length):
        """Запам'ятовує позицію й довжину."""
        self._pos = pos
        self._length = length
        self._removed = ""

    def execute(self, editor):
        """Видаляє текст і запам'ятовує його."""
        self._removed = editor.delete(self._pos, self._length)

    def undo(self, editor):
        """Повертає видалений текст."""
        editor.insert(self._pos, self._removed)
