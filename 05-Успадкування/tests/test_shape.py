import pytest

from shape import Rectangle, Shape, Square


def test_area_of_rectangle_and_square():
    assert Rectangle(4, 3).area() == 12
    assert Square(5).area() == 25


def test_square_has_equal_sides():
    square = Square(5)
    assert square.width == square.height == 5


def test_isinstance_checks():
    square = Square(2)
    assert isinstance(square, Square)
    assert isinstance(square, Rectangle)
    assert isinstance(square, Shape)
    assert not isinstance(Rectangle(2, 3), Square)
    assert issubclass(Square, Shape)


def test_describe_uses_area_of_subclass():
    assert Square(5).describe() == "Квадрат: площа 25"
    assert Rectangle(4, 3).describe() == "Прямокутник: площа 12"


def test_base_shape_has_no_area():
    with pytest.raises(NotImplementedError):
        Shape("Фігура").area()


@pytest.mark.parametrize("side", [0, -1, "5", None])
def test_invalid_sides_raise_error(side):
    with pytest.raises(ValueError):
        Rectangle(side, 3)
    with pytest.raises(ValueError):
        Square(side)


def test_empty_shape_name_raises_error():
    with pytest.raises(ValueError):
        Shape("")
