class Book:
    """Книга існує незалежно від бібліотеки та читачів (агрегація)."""

    def __init__(self, title, author):
        """Створює книгу; назва й автор не можуть бути порожніми."""
        if not title or not author:
            raise ValueError("Назва й автор не можуть бути порожніми")
        self._title = title
        self._author = author

    @property
    def title(self):
        """Повертає назву книги (лише читання)."""
        return self._title

    @property
    def author(self):
        """Повертає автора книги (лише читання)."""
        return self._author


class Library:
    """Агрегація: бібліотека містить книги, але не створює їх."""

    def __init__(self):
        """Створює порожню бібліотеку."""
        self._books = {}

    def __len__(self):
        """Повертає кількість книг у бібліотеці."""
        return len(self._books)

    def add(self, book):
        """Додає книгу, створену поза бібліотекою."""
        if not isinstance(book, Book):
            raise TypeError("Очікується об'єкт Book")
        if book.title in self._books:
            raise ValueError(f"Книга «{book.title}» уже є")
        self._books[book.title] = book

    def remove(self, title):
        """Забирає книгу з бібліотеки й повертає її."""
        if title not in self._books:
            raise KeyError(title)
        return self._books.pop(title)

    def titles(self):
        """Повертає кортеж назв книг (лише для читання)."""
        return tuple(self._books)


class Reader:
    """Агрегація: читач тимчасово тримає книги з бібліотеки."""

    def __init__(self, name):
        """Створює читача; ім'я не може бути порожнім."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = name.strip()
        self._books = {}

    def books(self):
        """Повертає кортеж книг, які є в читача."""
        return tuple(self._books.values())

    def borrow(self, library, title):
        """Переносить книгу з бібліотеки до читача."""
        if title in self._books:
            raise ValueError("Читач уже має цю книгу")
        self._books[title] = library.remove(title)

    def give_back(self, library, title):
        """Повертає книгу читача до бібліотеки."""
        if title not in self._books:
            raise KeyError(title)
        library.add(self._books[title])
        del self._books[title]
