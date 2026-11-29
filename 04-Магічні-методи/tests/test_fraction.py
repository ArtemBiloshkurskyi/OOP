import pytest

from fraction import Fraction


def test_fraction_is_reduced_automatically():
    fraction = Fraction(2, 4)
    assert (fraction.numerator, fraction.denominator) == (1, 2)
    negative = Fraction(3, -6)
    assert (negative.numerator, negative.denominator) == (-1, 2)
    zero = Fraction(0, 5)
    assert (zero.numerator, zero.denominator) == (0, 1)


def test_arithmetic_returns_new_fractions():
    half, third = Fraction(1, 2), Fraction(1, 3)
    assert half + third == Fraction(5, 6)
    assert half - third == Fraction(1, 6)
    assert half * third == Fraction(1, 6)
    assert half / third == Fraction(3, 2)
    assert (half.numerator, half.denominator) == (1, 2)
    assert (third.numerator, third.denominator) == (1, 3)


def test_comparisons():
    half, third = Fraction(1, 2), Fraction(1, 3)
    assert third < half and half > third
    assert third <= third and half >= half
    assert Fraction(1, 2) == Fraction(2, 4)
    assert Fraction(1, 2) != third


def test_float_str_and_repr():
    assert float(Fraction(1, 4)) == 0.25
    assert str(Fraction(1, 2)) == "1/2"
    assert str(Fraction(6, 2)) == "3"
    assert repr(Fraction(1, 2)) == "Fraction(1, 2)"


def test_equal_fractions_have_equal_hash():
    assert hash(Fraction(1, 2)) == hash(Fraction(2, 4))
    assert len({Fraction(1, 2), Fraction(2, 4)}) == 1


def test_invalid_values_raise_error():
    with pytest.raises(ValueError):
        Fraction(1, 0)
    with pytest.raises(ValueError):
        Fraction(1.5, 2)
    with pytest.raises(ValueError):
        Fraction("1", 2)


def test_division_by_zero_fraction_raises_error():
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 2) / Fraction(0, 1)


def test_incompatible_types_give_not_implemented():
    half = Fraction(1, 2)
    assert half.__add__(1) is NotImplemented
    assert half.__truediv__("a") is NotImplemented
    assert half.__eq__(0.5) is NotImplemented
    assert half != 0.5
    with pytest.raises(TypeError):
        half + 1
    with pytest.raises(TypeError):
        half < 1
