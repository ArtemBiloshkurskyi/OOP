import math

import pytest

from shape_factory import ShapeFactory
from shapes import Shape


def total_area(shapes):
    """Клієнтський код: працює лише з абстракцією Shape."""
    return sum(shape.area() for shape in shapes)


def test_built_in_kinds():
    factory = ShapeFactory()
    assert factory.create("circle", 1).area() == pytest.approx(math.pi)
    assert factory.create("rect", 2, 3).area() == 6
    assert factory.create("square", 4).area() == 16


def test_products_are_shapes():
    factory = ShapeFactory()
    shapes = [factory.create("rect", 1, 2), factory.create("square", 2)]
    assert all(isinstance(shape, Shape) for shape in shapes)
    assert total_area(shapes) == 6


def test_unknown_kind():
    with pytest.raises(ValueError):
        ShapeFactory().create("hexagon", 1)


def test_new_kind_without_changing_factory():
    class Triangle(Shape):
        def __init__(self, base, height):
            self._base, self._height = base, height

        def area(self):
            return self._base * self._height / 2

    factory = ShapeFactory()
    factory.register("triangle", Triangle)
    assert factory.create("triangle", 4, 5).area() == 10


@pytest.mark.parametrize("args", [(0,), (-1,), ("1",)])
def test_invalid_size(args):
    with pytest.raises(ValueError):
        ShapeFactory().create("circle", *args)


def test_invalid_registration():
    with pytest.raises(ValueError):
        ShapeFactory().register("", int)
    with pytest.raises(TypeError):
        ShapeFactory().register("x", 5)


def test_factories_do_not_share_registry():
    first, second = ShapeFactory(), ShapeFactory()
    first.register("dot", lambda: None)
    with pytest.raises(ValueError):
        second.create("dot")
