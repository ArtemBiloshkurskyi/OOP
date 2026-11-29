import pytest

from bag import Bag


def test_getitem_and_setitem():
    bag = Bag()
    assert bag["a"] == 0
    bag["a"] = 3
    assert bag["a"] == 3
    assert len(bag) == 3


def test_setting_zero_removes_element():
    bag = Bag(["a", "a"])
    bag["a"] = 0
    assert "a" not in bag
    assert len(bag) == 0
    assert bag["missing"] == 0
    assert len(bag) == 0


def test_len_in_and_iteration_with_repeats():
    bag = Bag("aab")
    assert len(bag) == 3
    assert "a" in bag and "z" not in bag
    assert sorted(bag) == ["a", "a", "b"]


def test_add_merges_into_new_bag():
    first, second = Bag("aab"), Bag("bc")
    merged = first + second
    assert merged == Bag("aabbc")
    assert first == Bag("aab") and second == Bag("bc")


def test_equality_ignores_order():
    assert Bag("abc") == Bag("cba")
    assert Bag("aab") != Bag("abb")
    assert Bag() == Bag()


def test_str_and_repr():
    assert str(Bag("aab")) == "{a: 2, b: 1}"
    assert repr(Bag("ab")) == "Bag(['a', 'b'])"


@pytest.mark.parametrize("count", [-1, 1.5, "2", None])
def test_invalid_count_raises_error(count):
    bag = Bag()
    with pytest.raises(ValueError):
        bag["a"] = count
    assert len(bag) == 0


@pytest.mark.parametrize("items", [5, None, [[1], [2]]])
def test_invalid_items_raise_error(items):
    with pytest.raises(ValueError):
        Bag(items)


def test_incompatible_types_give_not_implemented():
    bag = Bag("a")
    assert bag.__add__(5) is NotImplemented
    assert bag.__eq__(5) is NotImplemented
    assert bag != "a"
    with pytest.raises(TypeError):
        bag + 5
