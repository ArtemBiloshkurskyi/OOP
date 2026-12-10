def ensure_text(value, what):
    """Перевіряє, що значення є непорожнім рядком, і повертає його."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} не може бути порожнім")
    return value.strip()


class Book:
    """Книга: знає назву, автора й чи доступна для видачі."""

    def __init__(self, title, author):
        """Створює доступну книгу."""
        self.title = ensure_text(title, "Назва")
        self.author = ensure_text(author, "Автор")
        self._available = True

    def is_available(self):
        """Повертає True, якщо книгу можна видати."""
        return self._available

    def take(self):
        """Позначає книгу виданою."""
        self._available = False

    def give_back(self):
        """Позначає книгу поверненою."""
        self._available = True


class Member:
    """Читач бібліотеки."""

    def __init__(self, name):
        """Створює читача з іменем."""
        self.name = ensure_text(name, "Ім'я")


class Loan:
    """Позика: хто взяв яку книгу."""

    def __init__(self, member, book):
        """Створює позику."""
        self.member = member
        self.book = book
