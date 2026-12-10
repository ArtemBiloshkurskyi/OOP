import pytest

from library import Library, LibraryError
from library_models import Book, Member


@pytest.fixture
def library():
    lib = Library()
    lib.add_book(Book("Кобзар", "Шевченко"))
    lib.register(Member("Оля"))
    return lib


def test_lend_returns_loan(library):
    member = Member("Іван")
    library.register(member)
    loan = library.lend(member, "Кобзар")
    assert loan.member is member
    assert loan.book.title == "Кобзар"
    assert loan.book.is_available() is False


def test_lend_unknown_book(library):
    member = Member("Іван")
    library.register(member)
    with pytest.raises(LibraryError):
        library.lend(member, "Лісова пісня")


def test_lend_already_lent(library):
    first, second = Member("Іван"), Member("Петро")
    library.register(first)
    library.register(second)
    library.lend(first, "Кобзар")
    with pytest.raises(LibraryError):
        library.lend(second, "Кобзар")


def test_lend_unregistered_member(library):
    with pytest.raises(LibraryError):
        library.lend(Member("Чужий"), "Кобзар")


def test_return_makes_book_available_again(library):
    member = Member("Іван")
    library.register(member)
    loan = library.lend(member, "Кобзар")
    library.return_book(loan)
    assert loan.book.is_available() is True
    assert library.lend(member, "Кобзар").book is loan.book


def test_return_twice_fails(library):
    member = Member("Іван")
    library.register(member)
    loan = library.lend(member, "Кобзар")
    library.return_book(loan)
    with pytest.raises(LibraryError):
        library.return_book(loan)


def test_two_copies_are_lent_separately(library):
    library.add_book(Book("Кобзар", "Шевченко"))
    member = Member("Іван")
    library.register(member)
    first = library.lend(member, "Кобзар")
    second = library.lend(member, "Кобзар")
    assert first.book is not second.book


@pytest.mark.parametrize("title, author", [("", "a"), ("a", " "), (1, "a")])
def test_invalid_book(title, author):
    with pytest.raises(ValueError):
        Book(title, author)


def test_invalid_types(library):
    with pytest.raises(TypeError):
        library.add_book("книга")
    with pytest.raises(TypeError):
        library.register("читач")
