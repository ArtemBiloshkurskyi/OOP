import pytest

from duck_typing import Duck, Person, Robot, chorus


class Silent:
    """Клас без методу quote()."""


class Parrot:
    """Клас, у якого quote є звичайним рядком, а не методом."""

    quote = "не метод"


def test_chorus_collects_quotes_of_unrelated_classes():
    objs = [Duck(), Robot("RX-78"), Person("Іван", "Привіт!")]
    assert chorus(objs) == ["Кря!", "RX-78: бззз", "Привіт!"]


def test_objects_without_quote_are_skipped():
    assert chorus([Duck(), Silent(), 42, "рядок", None]) == ["Кря!"]


def test_non_callable_quote_is_skipped():
    assert chorus([Parrot(), Duck()]) == ["Кря!"]


def test_empty_list_gives_empty_chorus():
    assert chorus([]) == []


def test_classes_have_no_common_ancestor():
    for cls in (Duck, Robot, Person):
        assert cls.__bases__ == (object,)
    assert not issubclass(Duck, Robot) and not issubclass(Person, Duck)


@pytest.mark.parametrize("model", ["", "   ", None])
def test_invalid_robot_raises_error(model):
    with pytest.raises(ValueError):
        Robot(model)


def test_invalid_person_raises_error():
    with pytest.raises(ValueError):
        Person("", "Привіт!")
    with pytest.raises(ValueError):
        Person("Іван", "")
