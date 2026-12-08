import copy


class Database:
    """Проста база даних у вигляді словника «ключ - значення»."""

    def __init__(self, data=None):
        """Створює базу, копіюючи початкові дані."""
        if data is not None and not isinstance(data, dict):
            raise ValueError("Дані мають бути словником")
        self._data = copy.deepcopy(data or {})

    @property
    def data(self):
        """Повертає копію даних (змінити базу через неї не можна)."""
        return copy.deepcopy(self._data)

    def set(self, key, value):
        """Записує значення; ключ має бути непорожнім рядком."""
        if not isinstance(key, str) or not key:
            raise ValueError("Ключ має бути непорожнім рядком")
        self._data[key] = value

    def get(self, key):
        """Повертає значення за ключем (KeyError, якщо його немає)."""
        return self._data[key]

    def delete(self, key):
        """Видаляє ключ (KeyError, якщо його немає)."""
        del self._data[key]

    def snapshot(self):
        """Повертає знімок поточного стану."""
        return copy.deepcopy(self._data)

    def restore(self, snapshot):
        """Повертає базу до стану зі знімка."""
        self._data = copy.deepcopy(snapshot)


class Transaction:
    """Менеджер контексту: відкочує зміни, якщо всередині with є виняток."""

    def __init__(self, db):
        """Створює транзакцію для бази db."""
        if not isinstance(db, Database):
            raise TypeError("Очікується об'єкт Database")
        self._db = db
        self._snapshot = None

    def __enter__(self):
        """Робить знімок стану й повертає базу."""
        self._snapshot = self._db.snapshot()
        return self._db

    def __exit__(self, exc_type, exc_value, traceback):
        """Відкочує зміни при винятку; сам виняток не гасить."""
        if exc_type is not None:
            self._db.restore(self._snapshot)
        return False
