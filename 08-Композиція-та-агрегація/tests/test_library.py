import gc
import weakref

import pytest

from library import Book, Library, Reader


def make_library():
    library = Library()
    library.add(Book("Кобзар", "Шевченко"))
    library.add(Book("Тіні", "Коцюбинський"))
    return library


def test_borrow_moves_book_from_library_to_reader():
    library, reader = make_library(), Reader("Олена")
    reader.borrow(library, "Кобзар")
    assert library.titles() == ("Тіні",)
    assert [b.title for b in reader.books()] == ["Кобзар"]


def test_give_back_returns_book_to_library():
    library, reader = make_library(), Reader("Олена")
    reader.borrow(library, "Кобзар")
    reader.give_back(library, "Кобзар")
    assert sorted(library.titles()) == ["Кобзар", "Тіні"]
    assert reader.books() == ()


def test_books_live_after_library_is_destroyed():
    book = Book("Кобзар", "Шевченко")
    library, reader = Library(), Reader("Олена")
    library.add(book)
    reader.borrow(library, "Кобзар")
    reference = weakref.ref(book)
    del library
    gc.collect()
    assert reference() is book
    assert reader.books() == (book,)
    assert book.title == "Кобзар"


def test_book_exists_without_any_library():
    book = Book("Кобзар", "Шевченко")
    assert (book.title, book.author) == ("Кобзар", "Шевченко")
    assert len(Library()) == 0


def test_missing_book_raises_key_error():
    library, reader = make_library(), Reader("Олена")
    with pytest.raises(KeyError):
        reader.borrow(library, "Немає")
    with pytest.raises(KeyError):
        reader.give_back(library, "Кобзар")


def test_library_rejects_duplicates_and_wrong_types():
    library = make_library()
    with pytest.raises(ValueError):
        library.add(Book("Кобзар", "Інший"))
    with pytest.raises(TypeError):
        library.add("Кобзар")
    assert len(library) == 2


def test_reader_cannot_borrow_same_title_twice():
    library, reader = make_library(), Reader("Олена")
    reader.borrow(library, "Кобзар")
    library.add(Book("Кобзар", "Копія"))
    with pytest.raises(ValueError):
        reader.borrow(library, "Кобзар")
    assert len(library) == 2


def test_outside_code_cannot_change_book_or_titles():
    library = make_library()
    assert isinstance(library.titles(), tuple)
    with pytest.raises(AttributeError):
        Book("А", "Б").title = "Інша"


@pytest.mark.parametrize("title, author", [("", "Автор"), ("Назва", ""),
                                           (None, "Автор")])
def test_invalid_book_raises_error(title, author):
    with pytest.raises(ValueError):
        Book(title, author)


def test_invalid_reader_name_raises_error():
    with pytest.raises(ValueError):
        Reader("  ")
