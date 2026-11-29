import pytest

from complex import Complex


def test_add_and_sub_with_complex_and_real():
    number = Complex(1, 2)
    assert number + Complex(3, 4) == Complex(4, 6)
    assert number + 2 == Complex(3, 2)
    assert 2 + number == Complex(3, 2)
    assert number - Complex(3, 4) == Complex(-2, -2)
    assert 5 - number == Complex(4, -2)
    assert (number.real, number.imag) == (1, 2)


def test_multiplication():
    assert Complex(1, 2) * Complex(3, 4) == Complex(-5, 10)
    assert Complex(1, 2) * 2 == Complex(2, 4)
    assert 2 * Complex(1, 2) == Complex(2, 4)


def test_abs_and_conjugate():
    assert abs(Complex(3, 4)) == pytest.approx(5)
    assert Complex(3, 4).conjugate() == Complex(3, -4)
    assert abs(Complex(0, 0)) == 0


def test_equality_with_real_numbers_and_hash():
    assert Complex(2, 0) == 2
    assert Complex(2, 1) != 2
    assert hash(Complex(2, 0)) == hash(2)


def test_str_and_repr():
    assert str(Complex(3, 4)) == "3+4i"
    assert str(Complex(3, -4)) == "3-4i"
    assert str(Complex(1.5)) == "1.5+0i"
    assert repr(Complex(3, 4)) == "Complex(3, 4)"


@pytest.mark.parametrize("real, imag", [("a", 0), (1, None), (None, 1)])
def test_invalid_parts_raise_error(real, imag):
    with pytest.raises(ValueError):
        Complex(real, imag)


def test_incompatible_types_give_not_implemented():
    number = Complex(1, 2)
    assert number.__add__("x") is NotImplemented
    assert number.__sub__(None) is NotImplemented
    assert number.__mul__("x") is NotImplemented
    assert number.__eq__("x") is NotImplemented
    with pytest.raises(TypeError):
        number + "x"
    with pytest.raises(TypeError):
        "x" - number
