class History:
    """Command (виклик): виконує команди над отримувачем, веде undo/redo."""

    def __init__(self, receiver):
        """Запам'ятовує отримувача, над яким виконуються команди."""
        self._receiver = receiver
        self._done = []
        self._undone = []

    def execute(self, command):
        """Виконує команду; нова команда стирає redo."""
        command.execute(self._receiver)
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        """Скасовує останню команду."""
        if not self._done:
            raise ValueError("Нічого скасовувати")
        command = self._done.pop()
        command.undo(self._receiver)
        self._undone.append(command)

    def redo(self):
        """Повторює останню скасовану команду."""
        if not self._undone:
            raise ValueError("Нічого повторювати")
        command = self._undone.pop()
        command.execute(self._receiver)
        self._done.append(command)
