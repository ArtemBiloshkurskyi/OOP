import inspect

import pytest

from bst import BST


def make_tree(values):
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


def test_in_order_traversal_is_sorted():
    tree = make_tree([5, 3, 8, 1, 4, 7, 9])
    assert list(tree) == [1, 3, 4, 5, 7, 8, 9]


def test_contains_and_len_ignore_duplicates():
    tree = make_tree([5, 3, 5, 3, 8])
    assert len(tree) == 3
    assert 3 in tree and 8 in tree
    assert 4 not in tree


def test_height_of_balanced_and_degenerate_trees():
    assert make_tree([2, 1, 3]).height() == 2
    assert make_tree([1, 2, 3]).height() == 3
    assert make_tree([5]).height() == 1


def test_min_and_max():
    tree = make_tree([5, 3, 8, 1, 9])
    assert tree.min() == 1
    assert tree.max() == 9
    single = make_tree([7])
    assert single.min() == single.max() == 7


def test_traversal_is_a_lazy_generator():
    tree = make_tree([2, 1, 3])
    iterator = iter(tree)
    assert inspect.isgenerator(iterator)
    assert next(iterator) == 1
    assert next(iterator) == 2


def test_empty_tree_boundaries():
    tree = BST()
    assert len(tree) == 0
    assert tree.height() == 0
    assert list(tree) == []
    assert 1 not in tree
    with pytest.raises(ValueError):
        tree.min()
    with pytest.raises(ValueError):
        tree.max()


def test_works_with_strings():
    tree = make_tree(["м", "а", "я"])
    assert list(tree) == ["а", "м", "я"]
    assert tree.max() == "я"


def test_incomparable_values_raise_type_error():
    tree = make_tree([1, 2])
    with pytest.raises(TypeError):
        tree.insert("а")
