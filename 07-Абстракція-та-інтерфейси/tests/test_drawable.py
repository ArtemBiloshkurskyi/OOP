import pytest

from drawable import Circle, Drawable, Label, render_all


class Square:
    """Ще один клас без спільного предка, але з методом draw()."""

    def draw(self):
        """Повертає зображення квадрата."""
        return "Квадрат"


def test_render_all_draws_only_matching_objects():
    items = [Circle(2), Label("Привіт"), 42, "рядок", None]
    assert render_all(items) == ["Коло радіусом 2", "Підпис: Привіт"]


def test_classes_do_not_inherit_drawable():
    assert Drawable not in Circle.__mro__
    assert Drawable not in Label.__mro__


def test_objects_match_protocol_structurally():
    assert isinstance(Circle(1), Drawable)
    assert isinstance(Label("а"), Drawable)
    assert isinstance(Square(), Drawable)
    assert not isinstance(42, Drawable)


def test_new_class_works_without_changes_in_render_all():
    assert render_all([Square(), Circle(1)]) == [
        "Квадрат", "Коло радіусом 1"]


def test_render_all_of_empty_list_is_empty():
    assert render_all([]) == []
    assert render_all([1, "a"]) == []


def test_protocol_cannot_be_created():
    with pytest.raises(TypeError):
        Drawable()


@pytest.mark.parametrize("radius", [0, -1, "2", None])
def test_invalid_circle_raises_error(radius):
    with pytest.raises(ValueError):
        Circle(radius)


def test_invalid_label_and_items_raise_errors():
    with pytest.raises(ValueError):
        Label("")
    with pytest.raises(ValueError):
        render_all(None)
