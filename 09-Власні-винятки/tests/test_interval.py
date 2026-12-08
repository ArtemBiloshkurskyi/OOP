import pytest

from interval import Interval, InvariantError


def test_shift_widen_and_set_lo_keep_invariant():
    interval = Interval(0, 10)
    interval.shift(5)
    assert (interval.lo, interval.hi) == (5, 15)
    interval.widen(2)
    assert (interval.lo, interval.hi) == (3, 17)
    interval.set_lo(10)
    assert (interval.lo, interval.hi) == (10, 17)


def test_violating_widen_raises_error_and_does_not_change_object():
    interval = Interval(0, 10)
    with pytest.raises(InvariantError) as info:
        interval.widen(-6)
    assert (info.value.lo, info.value.hi) == (6, 4)
    assert (interval.lo, interval.hi) == (0, 10)


def test_violating_set_lo_raises_error_and_does_not_change_object():
    interval = Interval(0, 10)
    with pytest.raises(InvariantError):
        interval.set_lo(11)
    assert (interval.lo, interval.hi) == (0, 10)


def test_invalid_constructor_raises_invariant_error():
    with pytest.raises(InvariantError):
        Interval(5, 1)


def test_boundaries_where_lo_equals_hi_are_allowed():
    assert Interval(3, 3).lo == 3
    interval = Interval(0, 10)
    interval.set_lo(10)
    interval.widen(0)
    assert (interval.lo, interval.hi) == (10, 10)
    interval = Interval(0, 10)
    interval.widen(-5)
    assert (interval.lo, interval.hi) == (5, 5)


@pytest.mark.parametrize("value", ["1", None, [1]])
def test_non_numbers_raise_value_error_and_keep_state(value):
    interval = Interval(0, 10)
    with pytest.raises(ValueError):
        interval.set_lo(value)
    with pytest.raises(ValueError):
        Interval(value, 10)
    assert (interval.lo, interval.hi) == (0, 10)


def test_invariant_error_is_a_value_error_and_bounds_are_read_only():
    assert issubclass(InvariantError, ValueError)
    interval = Interval(0, 1)
    with pytest.raises(AttributeError):
        interval.lo = 5
