from abc import ABC, abstractmethod


class Storage(ABC):
    """Інтерфейс сховища «ключ - значення»."""

    @abstractmethod
    def save(self, key, value):
        """Зберігає значення за ключем."""

    @abstractmethod
    def load(self, key):
        """Повертає значення за ключем; якщо його немає, кидає KeyError."""

    @abstractmethod
    def delete(self, key):
        """Видаляє ключ; якщо його немає, кидає KeyError."""

    @abstractmethod
    def keys(self):
        """Повертає список усіх ключів."""


class MemoryStorage(Storage):
    """Сховище у пам'яті на основі словника."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._data = {}

    def save(self, key, value):
        """Зберігає значення; ключ має бути непорожнім рядком."""
        if not isinstance(key, str) or not key:
            raise ValueError("Ключ має бути непорожнім рядком")
        self._data[key] = value

    def load(self, key):
        """Повертає значення за ключем."""
        if key not in self._data:
            raise KeyError(key)
        return self._data[key]

    def delete(self, key):
        """Видаляє ключ зі сховища."""
        if key not in self._data:
            raise KeyError(key)
        del self._data[key]

    def keys(self):
        """Повертає список ключів у порядку додавання."""
        return list(self._data)


class CountingStorage(Storage):
    """Обгортка над сховищем, що рахує всі звернення до нього."""

    def __init__(self, storage):
        """Обгортає інше сховище."""
        if not isinstance(storage, Storage):
            raise TypeError("Очікується об'єкт Storage")
        self._storage = storage
        self._operations = 0

    @property
    def operations(self):
        """Повертає кількість викликів save, load, delete і keys."""
        return self._operations

    def save(self, key, value):
        """Рахує операцію й зберігає значення."""
        self._operations += 1
        self._storage.save(key, value)

    def load(self, key):
        """Рахує операцію й повертає значення."""
        self._operations += 1
        return self._storage.load(key)

    def delete(self, key):
        """Рахує операцію й видаляє ключ."""
        self._operations += 1
        self._storage.delete(key)

    def keys(self):
        """Рахує операцію й повертає ключі."""
        self._operations += 1
        return self._storage.keys()
