import pytest

from vector import Vector


def test_add_and_sub_return_new_vectors():
    first, second = Vector(1, 2), Vector(3, 5)
    total, difference = first + second, first - second
    assert total == Vector(4, 7)
    assert difference == Vector(-2, -3)
    assert total is not first and total is not second
    assert (first.x, first.y) == (1, 2)
    assert (second.x, second.y) == (3, 5)


def test_multiplication_by_number_from_both_sides():
    vector = Vector(1, 2)
    assert vector * 3 == Vector(3, 6)
    assert 3 * vector == Vector(3, 6)
    assert 0.5 * vector == Vector(0.5, 1.0)
    assert (vector.x, vector.y) == (1, 2)


def test_neg_abs_and_dot():
    assert -Vector(1, -2) == Vector(-1, 2)
    assert abs(Vector(3, 4)) == pytest.approx(5)
    assert Vector(1, 2).dot(Vector(3, 4)) == 11
    assert Vector(1, 0).dot(Vector(0, 1)) == 0


def test_zero_vector_boundary():
    zero = Vector(0, 0)
    assert abs(zero) == 0
    assert zero == -zero
    assert zero * 5 == zero


def test_equality_with_other_types_is_false():
    assert Vector(1, 2) != (1, 2)
    assert not Vector(1, 2) == "1, 2"


def test_str_and_repr():
    assert str(Vector(3, 4)) == "(3, 4)"
    assert repr(Vector(3, 4)) == "Vector(3, 4)"


@pytest.mark.parametrize("x, y", [("1", 2), (1, None), ([], 0)])
def test_invalid_coordinates_raise_error(x, y):
    with pytest.raises(ValueError):
        Vector(x, y)


def test_incompatible_types_give_not_implemented():
    vector = Vector(1, 2)
    assert vector.__add__(5) is NotImplemented
    assert vector.__sub__("a") is NotImplemented
    assert vector.__mul__("a") is NotImplemented
    assert vector.__eq__(5) is NotImplemented
    with pytest.raises(TypeError):
        vector + 5
    with pytest.raises(TypeError):
        "a" * vector
    with pytest.raises(TypeError):
        vector.dot(5)
