from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Стан завдання."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Пріоритет завдання; значення можна порівнювати як числа."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


NEXT_STATUS = {Status.TODO: Status.DOING, Status.DOING: Status.DONE}


@dataclass
class Task:
    """Завдання з назвою, пріоритетом і станом."""

    title: str
    priority: Priority
    status: Status = Status.TODO

    def __post_init__(self):
        """Перевіряє назву, пріоритет і стан."""
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(self.priority, Priority):
            raise ValueError("Пріоритет має бути з Priority")
        if not isinstance(self.status, Status):
            raise ValueError("Стан має бути зі Status")

    def advance(self):
        """Переводить завдання на наступний стан і повертає його."""
        if self.status not in NEXT_STATUS:
            raise ValueError("Завдання вже виконано")
        self.status = NEXT_STATUS[self.status]
        return self.status


def by_status(tasks, status):
    """Повертає завдання із заданим станом."""
    return [task for task in tasks if task.status == status]


def next_task(tasks):
    """Повертає незавершене завдання з найвищим пріоритетом або None."""
    unfinished = [task for task in tasks if task.status != Status.DONE]
    if not unfinished:
        return None
    return max(unfinished, key=lambda task: task.priority)
