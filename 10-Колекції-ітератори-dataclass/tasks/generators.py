from collections.abc import Sequence
from itertools import islice

FIRST_PRIME = 2


def _ensure_sequence(seq):
    """Перевіряє, що seq є послідовністю."""
    if not isinstance(seq, Sequence):
        raise ValueError("Очікується послідовність")


def _ensure_count(value, minimum, name):
    """Перевіряє, що value є цілим числом не менше minimum."""
    if not isinstance(value, int) or isinstance(value, bool) or (
            value < minimum):
        raise ValueError(f"{name} має бути цілим числом >= {minimum}")


def _chunks(seq, n):
    """Ліниво віддає шматки по n елементів."""
    for start in range(0, len(seq), n):
        yield seq[start:start + n]


def _windows(seq, k):
    """Ліниво віддає ковзні вікна завдовжки k."""
    for start in range(len(seq) - k + 1):
        yield seq[start:start + k]


def chunks(seq, n):
    """Повертає генератор шматків по n елементів (нічого не рахує наперед)."""
    _ensure_sequence(seq)
    _ensure_count(n, 1, "n")
    return _chunks(seq, n)


def windows(seq, k):
    """Повертає генератор ковзних вікон завдовжки k."""
    _ensure_sequence(seq)
    _ensure_count(k, 1, "k")
    return _windows(seq, k)


def take(iterable, n):
    """Повертає ітератор перших n елементів, не беручи зайвого."""
    _ensure_count(n, 0, "n")
    return islice(iterable, n)


def primes():
    """Нескінченний генератор простих чисел."""
    found = []
    candidate = FIRST_PRIME
    while True:
        if all(candidate % prime for prime in found
               if prime * prime <= candidate):
            found.append(candidate)
            yield candidate
        candidate += 1
