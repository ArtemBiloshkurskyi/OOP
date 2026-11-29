import pytest

from polynomial import Polynomial


@pytest.mark.parametrize("coefficients, text", [
    ([1, 0, 2], "1 + 2x^2"),
    ([0, 3], "3x"),
    ([1, -2], "1 - 2x"),
    ([-1, 1], "-1 + x"),
    ([0], "0"),
])
def test_str_format(coefficients, text):
    assert str(Polynomial(coefficients)) == text


def test_call_and_degree():
    polynomial = Polynomial([1, 0, 2])
    assert polynomial(2) == 9
    assert polynomial(0) == 1
    assert polynomial.degree == 2


def test_trailing_zeros_are_removed():
    assert Polynomial([1, 2, 0, 0]).degree == 1
    assert Polynomial([0, 0]).degree == 0


def test_add_and_mul_return_new_polynomials():
    first, second = Polynomial([1, 2]), Polynomial([0, 0, 3])
    assert str(first + second) == "1 + 2x + 3x^2"
    assert str(Polynomial([1, 1]) * Polynomial([1, 1])) == "1 + 2x + x^2"
    assert str(first) == "1 + 2x"
    assert str(second) == "3x^2"


def test_operations_with_numbers():
    polynomial = Polynomial([1, 2])
    assert polynomial * 2 == Polynomial([2, 4])
    assert 2 * polynomial == Polynomial([2, 4])
    assert polynomial + 1 == Polynomial([2, 2])
    assert 1 + polynomial == Polynomial([2, 2])


def test_repr_and_equality():
    assert repr(Polynomial([1, 2])) == "Polynomial([1, 2])"
    assert Polynomial([1, 2, 0]) == Polynomial([1, 2])
    assert hash(Polynomial([1, 2, 0])) == hash(Polynomial([1, 2]))


@pytest.mark.parametrize("coefficients", [[], "abc", 5, [1, "a"], None])
def test_invalid_coefficients_raise_error(coefficients):
    with pytest.raises(ValueError):
        Polynomial(coefficients)


def test_invalid_argument_raises_error():
    with pytest.raises(ValueError):
        Polynomial([1, 2])("a")


def test_incompatible_types_give_not_implemented():
    polynomial = Polynomial([1, 2])
    assert polynomial.__add__("x") is NotImplemented
    assert polynomial.__mul__(None) is NotImplemented
    assert polynomial.__eq__("x") is NotImplemented
    with pytest.raises(TypeError):
        polynomial + "x"
