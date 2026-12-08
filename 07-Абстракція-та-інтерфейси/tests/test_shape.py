import math

import pytest

from shape import Circle, Rect, Shape


def test_rect_area_and_perimeter():
    rect = Rect(3, 4)
    assert rect.area() == 12
    assert rect.perimeter() == 14


def test_circle_area_and_perimeter():
    circle = Circle(1)
    assert circle.area() == pytest.approx(math.pi)
    assert circle.perimeter() == pytest.approx(2 * math.pi)


def test_describe_is_inherited_and_uses_implementation():
    assert Rect(3, 4).describe() == "Rect: площа 12.00, периметр 14.00"
    assert Circle(1).describe() == "Circle: площа 3.14, периметр 6.28"


def test_abstract_shape_cannot_be_created():
    with pytest.raises(TypeError):
        Shape()


def test_incomplete_subclass_cannot_be_created():
    class NoPerimeter(Shape):
        def area(self):
            return 1

    with pytest.raises(TypeError):
        NoPerimeter()


def test_implementations_are_shapes():
    for shape in (Rect(1, 1), Circle(1)):
        assert isinstance(shape, Shape)


@pytest.mark.parametrize("radius", [0, -1, "1", None])
def test_invalid_circle_raises_error(radius):
    with pytest.raises(ValueError):
        Circle(radius)


@pytest.mark.parametrize("width, height", [(0, 1), (1, 0), (-1, 2), ("1", 2)])
def test_invalid_rect_raises_error(width, height):
    with pytest.raises(ValueError):
        Rect(width, height)
