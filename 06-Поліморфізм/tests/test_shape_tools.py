import pytest

from shape import Circle, Rectangle, Triangle
from shape_tools import largest, sort_by_area, total_area


def make_shapes():
    return [Rectangle(3, 4), Circle(1), Triangle(3, 4, 5)]


def test_total_area_of_mixed_shapes():
    assert total_area(make_shapes()) == pytest.approx(12 + 3.14159265 + 6)


def test_largest_returns_shape_with_biggest_area():
    shapes = make_shapes()
    assert largest(shapes) is shapes[0]


def test_sort_by_area_returns_new_sorted_list():
    shapes = make_shapes()
    result = sort_by_area(shapes)
    assert [s.__class__.__name__ for s in result] == [
        "Circle", "Triangle", "Rectangle"]
    assert shapes[0].__class__.__name__ == "Rectangle"


def test_empty_list_boundaries():
    assert total_area([]) == 0
    assert sort_by_area([]) == []
    with pytest.raises(ValueError):
        largest([])


def test_single_shape():
    shape = Circle(2)
    assert largest([shape]) is shape
    assert sort_by_area([shape]) == [shape]
