from library_models import Book, Loan, Member


class LibraryError(Exception):
    """Помилка бібліотеки: немає книги, вже видана, читач не зареєстрований."""


class Library:
    """Бібліотека: агрегує книги й читачів, володіє журналом позик."""

    def __init__(self):
        """Створює порожню бібліотеку."""
        self._books = []
        self._members = []
        self._loans = []

    def add_book(self, book):
        """Додає книгу до фонду."""
        if not isinstance(book, Book):
            raise TypeError("Очікується об'єкт Book")
        self._books.append(book)

    def register(self, member):
        """Реєструє читача."""
        if not isinstance(member, Member):
            raise TypeError("Очікується об'єкт Member")
        self._members.append(member)

    def lend(self, member, title):
        """Видає книгу читачу; повертає Loan або кидає LibraryError."""
        if member not in self._members:
            raise LibraryError("Читача не зареєстровано")
        book = self._find_available(title)
        book.take()
        loan = Loan(member, book)
        self._loans.append(loan)
        return loan

    def return_book(self, loan):
        """Приймає книгу назад і закриває позику."""
        if loan not in self._loans:
            raise LibraryError("Такої позики немає")
        loan.book.give_back()
        self._loans.remove(loan)

    def _find_available(self, title):
        """Шукає вільну книгу за назвою."""
        matches = [book for book in self._books if book.title == title]
        if not matches:
            raise LibraryError(f"Книги «{title}» немає")
        for book in matches:
            if book.is_available():
                return book
        raise LibraryError(f"Книгу «{title}» уже видано")
