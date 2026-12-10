import pytest

from shapes_lsp import Rectangle, Square, stretch, total_area


class LegacyRectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height


class LegacySquare(LegacyRectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def __setattr__(self, name, value):
        super().__setattr__("width", value)
        super().__setattr__("height", value)


def legacy_stretch(rect):
    rect.width = 5
    rect.height = 4
    return rect.area()


def test_old_hierarchy_was_broken():
    assert legacy_stretch(LegacyRectangle(1, 1)) == 20
    assert legacy_stretch(LegacySquare(1)) != 20


def test_stretch_rectangle():
    assert stretch(Rectangle(1, 1)).area() == 20
    assert stretch(Rectangle(10, 10)).area() == 20


def test_stretch_does_not_mutate_input():
    rect = Rectangle(2, 3)
    stretch(rect)
    assert rect.area() == 6


def test_square_is_a_separate_shape():
    assert not isinstance(Square(2), Rectangle)
    assert Square(3).area() == 9


def test_any_shape_substitutes():
    assert total_area([Rectangle(2, 3), Square(2)]) == 10
    assert total_area([]) == 0


@pytest.mark.parametrize("size", [0, -1, "2"])
def test_invalid_sizes(size):
    with pytest.raises(ValueError):
        Rectangle(size, 1)
    with pytest.raises(ValueError):
        Square(size)
