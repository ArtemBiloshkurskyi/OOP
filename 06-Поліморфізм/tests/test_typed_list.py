import pytest

from typed_list import TypedList, Weight, largest


def test_largest_for_numbers_and_strings():
    assert largest([3, 9, 4]) == 9
    assert largest(["a", "zz", "m"]) == "zz"
    assert largest([5]) == 5


def test_largest_with_key():
    assert largest(["a", "zz", "mmm"], key=len) == "mmm"
    assert largest([-5, 3, 4], key=abs) == -5


def test_largest_for_custom_class_with_lt():
    items = [Weight(5), Weight(12), Weight(7)]
    assert largest(items) is items[1]


def test_largest_of_empty_sequence_raises_error():
    with pytest.raises(ValueError):
        largest([])


def test_typed_list_accepts_only_given_type():
    numbers = TypedList(int)
    numbers.append(1)
    numbers.append(2)
    assert len(numbers) == 2
    assert list(numbers) == [1, 2]
    assert numbers[0] == 1
    assert largest(numbers) == 2


@pytest.mark.parametrize("item", ["a", 1.5, None, [1]])
def test_typed_list_rejects_other_types(item):
    numbers = TypedList(int)
    with pytest.raises(TypeError):
        numbers.append(item)
    assert len(numbers) == 0


def test_typed_list_of_custom_class_and_empty_list():
    weights = TypedList(Weight)
    assert len(weights) == 0
    weights.append(Weight(1))
    with pytest.raises(TypeError):
        weights.append(1)


@pytest.mark.parametrize("item_type", ["int", 5, None])
def test_invalid_item_type_raises_error(item_type):
    with pytest.raises(ValueError):
        TypedList(item_type)


def test_weight_validation_and_comparison():
    assert Weight(1) < Weight(2)
    assert Weight(1).__lt__(5) is NotImplemented
    with pytest.raises(ValueError):
        Weight(-1)
