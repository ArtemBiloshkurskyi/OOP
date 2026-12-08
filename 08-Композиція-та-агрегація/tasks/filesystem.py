from abc import ABC, abstractmethod

SEPARATOR = "/"


def _clean_name(name):
    """Повертає назву без пробілів по краях або кидає ValueError."""
    if not isinstance(name, str) or not name.strip() or SEPARATOR in name:
        raise ValueError("Назва має бути непорожньою і без символу «/»")
    return name.strip()


class Node(ABC):
    """Елемент рекурсивної композиції: спільний інтерфейс файлу й папки."""

    def __init__(self, name):
        """Зберігає назву елемента."""
        self._name = _clean_name(name)

    @property
    def name(self):
        """Повертає назву (лише читання)."""
        return self._name

    @abstractmethod
    def total_size(self):
        """Повертає сумарний розмір."""

    @abstractmethod
    def count_files(self):
        """Повертає кількість файлів."""

    def find(self, name):
        """Повертає назву вузла, якщо вона збігається, інакше None."""
        return self._name if self._name == name else None


class File(Node):
    """Файл: кінцевий елемент рекурсивної композиції."""

    def __init__(self, name, size):
        """Створює файл; розмір має бути цілим числом >= 0."""
        super().__init__(name)
        if not isinstance(size, int) or size < 0:
            raise ValueError("Розмір має бути цілим числом >= 0")
        self._size = size

    def total_size(self):
        """Повертає розмір файлу."""
        return self._size

    def count_files(self):
        """Повертає 1: це один файл."""
        return 1


class Folder(Node):
    """Композиція: папка сама створює вкладені файли та папки."""

    def __init__(self, name):
        """Створює порожню папку."""
        super().__init__(name)
        self._children = []

    def add_file(self, name, size):
        """Створює файл усередині папки й повертає його."""
        file = File(self._free_name(name), size)
        self._children.append(file)
        return file

    def add_folder(self, name):
        """Створює вкладену папку й повертає її."""
        folder = Folder(self._free_name(name))
        self._children.append(folder)
        return folder

    def total_size(self):
        """Повертає сумарний розмір усіх вкладених файлів."""
        return sum(child.total_size() for child in self._children)

    def count_files(self):
        """Повертає кількість файлів у всій ієрархії."""
        return sum(child.count_files() for child in self._children)

    def find(self, name):
        """Повертає шлях виду root/dir/file або None."""
        if self._name == name:
            return self._name
        for child in self._children:
            path = child.find(name)
            if path is not None:
                return f"{self._name}{SEPARATOR}{path}"
        return None

    def _free_name(self, name):
        """Перевіряє назву й відсутність дубліката в цій папці."""
        clean = _clean_name(name)
        if any(child.name == clean for child in self._children):
            raise ValueError(f"Елемент «{clean}» уже існує")
        return clean
