import pytest

from sorted_list import SortedList


def test_items_are_sorted_from_the_start_and_after_add():
    sorted_list = SortedList([5, 1, 3])
    assert list(sorted_list) == [1, 3, 5]
    sorted_list.add(4)
    sorted_list.add(0)
    sorted_list.add(9)
    assert list(sorted_list) == [0, 1, 3, 4, 5, 9]


def test_remove_deletes_one_occurrence():
    sorted_list = SortedList([1, 2, 2, 3])
    sorted_list.remove(2)
    assert list(sorted_list) == [1, 2, 3]


def test_remove_missing_item_raises_value_error():
    sorted_list = SortedList([1, 3])
    with pytest.raises(ValueError):
        sorted_list.remove(2)
    with pytest.raises(ValueError):
        sorted_list.remove(99)
    assert list(sorted_list) == [1, 3]


def test_contains_uses_sorted_order():
    sorted_list = SortedList([10, 20, 30])
    assert 20 in sorted_list
    assert 10 in sorted_list and 30 in sorted_list
    assert 25 not in sorted_list
    assert 5 not in sorted_list and 99 not in sorted_list


def test_len_getitem_iter_and_repr():
    sorted_list = SortedList(["б", "а", "в"])
    assert len(sorted_list) == 3
    assert sorted_list[0] == "а" and sorted_list[-1] == "в"
    assert sorted_list[1:] == ["б", "в"]
    assert [item for item in sorted_list] == ["а", "б", "в"]
    assert repr(sorted_list) == "SortedList(['а', 'б', 'в'])"


def test_empty_list_boundaries():
    sorted_list = SortedList()
    assert len(sorted_list) == 0
    assert 1 not in sorted_list
    assert list(sorted_list) == []
    with pytest.raises(IndexError):
        sorted_list[0]


def test_source_list_is_not_changed_or_shared():
    source = [3, 1, 2]
    sorted_list = SortedList(source)
    sorted_list.add(0)
    assert source == [3, 1, 2]


def test_incomparable_items_raise_type_error():
    with pytest.raises(TypeError):
        SortedList([1, "а"])
    sorted_list = SortedList([1, 2])
    with pytest.raises(TypeError):
        sorted_list.add("а")
