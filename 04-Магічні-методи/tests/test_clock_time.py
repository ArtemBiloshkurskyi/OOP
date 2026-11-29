import pytest

from clock_time import Time


def test_time_is_normalized():
    time = Time(0, 90, 75)
    assert (time.hours, time.minutes, time.seconds) == (1, 31, 15)
    assert str(time) == "01:31:15"
    assert repr(time) == "Time(1, 31, 15)"


def test_add_and_sub_return_new_objects():
    first, second = Time(1, 30), Time(0, 45)
    assert str(first + second) == "02:15:00"
    assert str(first - second) == "00:45:00"
    assert str(first) == "01:30:00"
    assert str(second) == "00:45:00"


def test_subtraction_cannot_go_below_zero():
    assert str(Time(1) - Time(1)) == "00:00:00"
    with pytest.raises(ValueError):
        Time(0, 30) - Time(1)


def test_comparisons_and_hash():
    assert Time(1) == Time(0, 60)
    assert Time(0, 59, 59) < Time(1)
    assert Time(2) >= Time(1, 59)
    assert hash(Time(1)) == hash(Time(0, 60))


def test_default_time_is_zero():
    assert str(Time()) == "00:00:00"


@pytest.mark.parametrize("parts", [(-1, 0, 0), (0, -5, 0), (1.5, 0, 0),
                                   ("1", 0, 0)])
def test_invalid_values_raise_error(parts):
    with pytest.raises(ValueError):
        Time(*parts)


def test_incompatible_types_give_not_implemented():
    time = Time(1)
    assert time.__add__(5) is NotImplemented
    assert time.__sub__("a") is NotImplemented
    assert time.__eq__(3600) is NotImplemented
    assert time != 3600
    with pytest.raises(TypeError):
        time + 5
    with pytest.raises(TypeError):
        time < 5
