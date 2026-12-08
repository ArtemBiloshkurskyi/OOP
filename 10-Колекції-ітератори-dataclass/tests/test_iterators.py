from itertools import islice

import pytest

from iterators import Countdown, Fibonacci


def test_fibonacci_gives_first_n_numbers():
    assert list(Fibonacci(8)) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_fibonacci_is_exhausted_after_first_pass():
    fib = Fibonacci(5)
    assert list(fib) == [0, 1, 1, 2, 3]
    assert list(fib) == []
    with pytest.raises(StopIteration):
        next(fib)


def test_fibonacci_is_its_own_iterator():
    fib = Fibonacci(3)
    assert iter(fib) is fib
    assert next(fib) == 0
    assert list(fib) == [1, 1]


def test_countdown_can_be_iterated_many_times():
    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]
    assert sum(countdown) == 6


def test_each_countdown_iteration_is_independent():
    countdown = Countdown(3)
    first, second = iter(countdown), iter(countdown)
    assert next(first) == 3
    assert next(first) == 2
    assert next(second) == 3


def test_iterators_are_lazy():
    assert list(islice(Fibonacci(10 ** 9), 4)) == [0, 1, 1, 2]
    assert list(islice(Countdown(10 ** 9), 2)) == [10 ** 9, 10 ** 9 - 1]


def test_zero_boundaries():
    assert list(Fibonacci(0)) == []
    assert list(Countdown(0)) == []
    assert list(Fibonacci(1)) == [0]


@pytest.mark.parametrize("n", [-1, 1.5, "3", None, True])
def test_invalid_n_raises_error(n):
    with pytest.raises(ValueError):
        Fibonacci(n)
    with pytest.raises(ValueError):
        Countdown(n)
