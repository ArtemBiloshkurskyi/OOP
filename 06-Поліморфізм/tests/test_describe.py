import pytest

from describe import Calculator, describe


@pytest.mark.parametrize("value, text", [
    (5, "Ціле число: 5"),
    (2.5, "Дробове число: 2.5"),
    ("hi", "Рядок довжиною 2"),
    ([1, 2], "Список, елементів: 2"),
    ({"a": 1}, "Словник, ключів: 1"),
])
def test_describe_for_each_registered_type(value, text):
    assert describe(value) == text


def test_describe_falls_back_to_default():
    assert describe(None) == "Невідомий тип: None"
    assert describe((1, 2)) == "Невідомий тип: (1, 2)"


def test_describe_boundaries():
    assert describe(0) == "Ціле число: 0"
    assert describe("") == "Рядок довжиною 0"
    assert describe([]) == "Список, елементів: 0"
    assert describe({}) == "Словник, ключів: 0"


def test_bool_is_handled_as_int():
    assert describe(True) == "Ціле число: True"


def test_calculator_adds_numbers_and_joins_strings():
    assert Calculator.add(1, 2, 3) == 6
    assert Calculator.add(1.5, 2.5) == 4.0
    assert Calculator.add("а", "б", "в") == "абв"
    assert Calculator().add([1], [2]) == [1, 2]
    assert Calculator.add(7) == 7


def test_calculator_invalid_usage_raises_error():
    with pytest.raises(ValueError):
        Calculator.add()
    with pytest.raises(TypeError):
        Calculator.add(1, "а")
