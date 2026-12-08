from collections.abc import Sequence

import pytest

from countdown import Countdown


def test_len_and_getitem():
    countdown = Countdown(5)
    assert len(countdown) == 5
    assert countdown[0] == 5
    assert countdown[4] == 1
    assert countdown[-1] == 1


def test_iteration_in_index_and_count_work_for_free():
    countdown = Countdown(5)
    assert list(countdown) == [5, 4, 3, 2, 1]
    assert 3 in countdown and 9 not in countdown
    assert countdown.index(2) == 3
    assert countdown.count(4) == 1
    assert list(reversed(countdown)) == [1, 2, 3, 4, 5]


def test_only_len_and_getitem_are_implemented():
    for name in ("__iter__", "__contains__", "index", "count",
                 "__reversed__"):
        assert name not in vars(Countdown)


def test_slices_return_lists():
    countdown = Countdown(5)
    assert countdown[1:3] == [4, 3]
    assert countdown[::-1] == [1, 2, 3, 4, 5]


def test_empty_countdown_boundaries():
    countdown = Countdown(0)
    assert len(countdown) == 0
    assert list(countdown) == []
    assert 1 not in countdown
    with pytest.raises(IndexError):
        countdown[0]


def test_index_errors():
    countdown = Countdown(3)
    with pytest.raises(IndexError):
        countdown[3]
    with pytest.raises(IndexError):
        countdown[-4]
    with pytest.raises(ValueError):
        countdown.index(99)
    with pytest.raises(TypeError):
        countdown["a"]


def test_countdown_is_a_sequence_and_sequence_is_abstract():
    assert isinstance(Countdown(2), Sequence)
    with pytest.raises(TypeError):
        Sequence()


@pytest.mark.parametrize("n", [-1, 1.5, "5", None])
def test_invalid_n_raises_error(n):
    with pytest.raises(ValueError):
        Countdown(n)
