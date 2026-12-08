import inspect

import pytest

from generators import chunks, primes, take, windows


class Spy(list):
    """Список, що рахує звернення до нього за індексом або зрізом."""

    def __init__(self, items):
        super().__init__(items)
        self.reads = 0

    def __getitem__(self, index):
        self.reads += 1
        return super().__getitem__(index)


def test_chunks_splits_sequence():
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(chunks("абвгд", 2)) == ["аб", "вг", "д"]


def test_windows_slide_over_sequence():
    assert list(windows([1, 2, 3, 4], 2)) == [[1, 2], [2, 3], [3, 4]]
    assert list(windows([1, 2], 3)) == []
    assert list(windows([1, 2, 3], 3)) == [[1, 2, 3]]


def test_take_returns_first_n_items():
    assert list(take([1, 2, 3, 4], 2)) == [1, 2]
    assert list(take([1], 5)) == [1]
    assert list(take([1, 2], 0)) == []


def test_primes_is_infinite_and_correct():
    assert list(take(primes(), 10)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    generator = primes()
    assert next(generator) == 2
    assert next(generator) == 3


def test_chunks_and_windows_are_lazy():
    spy = Spy(range(10))
    generator = chunks(spy, 2)
    assert spy.reads == 0
    assert next(generator) == [0, 1]
    assert spy.reads == 1
    spy = Spy(range(10))
    sliding = windows(spy, 3)
    assert spy.reads == 0
    next(sliding)
    assert spy.reads == 1


def test_take_does_not_consume_more_than_needed():
    produced = []

    def numbers():
        for number in range(100):
            produced.append(number)
            yield number

    taken = take(numbers(), 3)
    assert produced == []
    assert list(taken) == [0, 1, 2]
    assert produced == [0, 1, 2]


def test_results_are_generators_not_lists():
    assert inspect.isgenerator(chunks([1], 1))
    assert inspect.isgenerator(windows([1], 1))
    assert inspect.isgenerator(primes())
    assert not isinstance(take([1], 1), list)


def test_empty_sequence_boundaries():
    assert list(chunks([], 3)) == []
    assert list(windows([], 1)) == []


@pytest.mark.parametrize("n", [0, -1, 1.5, "2", None])
def test_invalid_size_raises_error(n):
    with pytest.raises(ValueError):
        chunks([1, 2], n)
    with pytest.raises(ValueError):
        windows([1, 2], n)


def test_invalid_arguments_raise_error():
    with pytest.raises(ValueError):
        chunks(5, 2)
    with pytest.raises(ValueError):
        take([1], -1)
