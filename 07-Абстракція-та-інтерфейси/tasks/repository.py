from abc import ABC, abstractmethod


class Student:
    """Студент з id та ім'ям (сутність для репозиторію)."""

    def __init__(self, student_id, name):
        """Створює студента; id має бути додатним цілим числом."""
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("id має бути додатним цілим числом")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.id = student_id
        self.name = name.strip()


class Repository(ABC):
    """Інтерфейс сховища сутностей з унікальним id."""

    @abstractmethod
    def add(self, entity):
        """Додає сутність; дублікат id кидає ValueError."""

    @abstractmethod
    def get(self, entity_id):
        """Повертає сутність за id; якщо її немає, кидає KeyError."""

    @abstractmethod
    def all(self):
        """Повертає список усіх сутностей."""

    @abstractmethod
    def remove(self, entity_id):
        """Видаляє сутність за id; якщо її немає, кидає KeyError."""


class InMemoryRepository(Repository):
    """Репозиторій студентів у пам'яті."""

    def __init__(self):
        """Створює порожній репозиторій."""
        self._items = {}

    def add(self, entity):
        """Додає студента."""
        if not isinstance(entity, Student):
            raise TypeError("Очікується об'єкт Student")
        if entity.id in self._items:
            raise ValueError(f"Студент з id {entity.id} уже існує")
        self._items[entity.id] = entity

    def get(self, entity_id):
        """Повертає студента за id."""
        if entity_id not in self._items:
            raise KeyError(entity_id)
        return self._items[entity_id]

    def all(self):
        """Повертає копію списку студентів у порядку додавання."""
        return list(self._items.values())

    def remove(self, entity_id):
        """Видаляє студента за id."""
        if entity_id not in self._items:
            raise KeyError(entity_id)
        del self._items[entity_id]


def demo():
    """Показує роботу репозиторію та заборону Repository()."""
    repository = InMemoryRepository()
    repository.add(Student(1, "Олена"))
    repository.add(Student(2, "Іван"))
    print([student.name for student in repository.all()])
    try:
        repository.add(Student(1, "Дублікат"))
    except ValueError as error:
        print("Помилка:", error)
    try:
        Repository()
    except TypeError as error:
        print("Repository() заборонено:", error)


if __name__ == "__main__":
    demo()
