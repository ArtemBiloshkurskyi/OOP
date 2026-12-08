class AppError(Exception):
    """Спільний базовий виняток застосунку."""


class NotFoundError(AppError):
    """Запис не знайдено в репозиторії; зберігає id."""

    def __init__(self, entity_id):
        """Запам'ятовує id, якого немає."""
        super().__init__(f"Запис {entity_id!r} не знайдено")
        self.entity_id = entity_id


class UserNotFoundError(AppError):
    """Користувача не знайдено (рівень сервісу); зберігає user_id."""

    def __init__(self, user_id):
        """Запам'ятовує id користувача."""
        super().__init__(f"Користувача {user_id!r} не знайдено")
        self.user_id = user_id


class BatchError(AppError):
    """Помилки пакетної обробки; зберігає список усіх помилок."""

    def __init__(self, errors):
        """Запам'ятовує всі помилки пакета."""
        super().__init__(f"Помилок у пакеті: {len(errors)}")
        self.errors = list(errors)


class Repository:
    """Шар даних: зберігає користувачів за id."""

    def __init__(self, users):
        """Створює репозиторій зі словника «id - ім'я»."""
        if not isinstance(users, dict):
            raise ValueError("Користувачі мають бути словником")
        self._users = dict(users)

    def get(self, entity_id):
        """Повертає ім'я за id або кидає NotFoundError."""
        if entity_id not in self._users:
            raise NotFoundError(entity_id)
        return self._users[entity_id]


class UserService:
    """Шар сервісу: перетворює помилки репозиторію на свої."""

    def __init__(self, repository):
        """Створює сервіс над репозиторієм."""
        self._repository = repository

    def get_user(self, user_id):
        """Повертає ім'я користувача; ланцюжок зберігає першопричину."""
        try:
            return self._repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    """Обробляє всі елементи; якщо були помилки, кидає BatchError в кінці."""
    results, errors = [], []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)
    if errors:
        raise BatchError(errors)
    return results
