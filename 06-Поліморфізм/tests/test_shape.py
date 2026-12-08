import math

import pytest

from shape import Circle, Rectangle, Shape, Triangle


def test_area_and_perimeter_of_circle():
    circle = Circle(1)
    assert circle.area() == pytest.approx(math.pi)
    assert circle.perimeter() == pytest.approx(2 * math.pi)


def test_area_and_perimeter_of_rectangle():
    rectangle = Rectangle(3, 4)
    assert rectangle.area() == 12
    assert rectangle.perimeter() == 14


def test_area_and_perimeter_of_triangle():
    triangle = Triangle(3, 4, 5)
    assert triangle.area() == pytest.approx(6)
    assert triangle.perimeter() == 12


def test_all_shapes_share_one_interface():
    for shape in (Circle(2), Rectangle(2, 3), Triangle(2, 2, 3)):
        assert isinstance(shape, Shape)
        assert shape.area() > 0 and shape.perimeter() > 0


def test_base_shape_is_abstract():
    with pytest.raises(NotImplementedError):
        Shape().area()
    with pytest.raises(NotImplementedError):
        Shape().perimeter()


@pytest.mark.parametrize("radius", [0, -1, "1", None])
def test_invalid_circle_raises_error(radius):
    with pytest.raises(ValueError):
        Circle(radius)


@pytest.mark.parametrize("width, height", [(0, 1), (1, 0), (-1, 2), ("1", 2)])
def test_invalid_rectangle_raises_error(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)


@pytest.mark.parametrize("sides", [(1, 2, 3), (1, 1, 5), (0, 1, 1),
                                   (-1, 2, 2)])
def test_invalid_triangle_raises_error(sides):
    with pytest.raises(ValueError):
        Triangle(*sides)
