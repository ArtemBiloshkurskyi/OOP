import pytest

from mixins import Book, EqMixin, Point, ReprMixin


def test_repr_is_built_from_attributes():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Book("Кобзар", "Шевченко", 200)) == (
        "Book(title='Кобзар', author='Шевченко', pages=200)")


def test_repr_follows_changes_of_attributes():
    point = Point(1, 2)
    point.x = 10
    assert repr(point) == "Point(x=10, y=2)"


def test_equality_by_attributes():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(1, 3)
    assert Book("А", "Б", 10) == Book("А", "Б", 10)
    assert Book("А", "Б", 10) != Book("А", "Б", 11)


def test_objects_of_different_types_are_not_equal():
    class Other(EqMixin):
        def __init__(self):
            self.x = 1
            self.y = 2

    assert Point(1, 2) != Other()
    assert Point(1, 2).__eq__(Other()) is NotImplemented
    assert Point(1, 2) != 5


def test_isinstance_checks():
    point = Point(1, 2)
    assert isinstance(point, ReprMixin)
    assert isinstance(point, EqMixin)
    assert isinstance(Book("А", "Б", 10), ReprMixin)
    assert not isinstance(point, Book)


def test_invalid_values_raise_error():
    with pytest.raises(ValueError):
        Point("1", 2)
    with pytest.raises(ValueError):
        Book("", "Автор", 10)
    with pytest.raises(ValueError):
        Book("Назва", "Автор", 0)
    with pytest.raises(ValueError):
        Book("Назва", "Автор", 1.5)
