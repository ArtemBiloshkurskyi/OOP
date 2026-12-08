import pytest

from retry import RetryError, retry


class Flaky:
    """Нестабільна функція: перші кілька викликів падають."""

    def __init__(self, failures):
        self.failures = failures
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.failures:
            raise ConnectionError(f"збій {self.calls}")
        return "ok"


def test_retry_succeeds_after_failures():
    flaky = Flaky(2)
    assert retry(flaky, 3, (ConnectionError,)) == "ok"
    assert flaky.calls == 3


def test_retry_stops_after_first_success():
    flaky = Flaky(0)
    assert retry(flaky, 5, (ConnectionError,)) == "ok"
    assert flaky.calls == 1


def test_exhausted_attempts_raise_retry_error_with_all_errors():
    flaky = Flaky(10)
    with pytest.raises(RetryError) as info:
        retry(flaky, 3, (ConnectionError,))
    assert len(info.value.errors) == 3
    assert [str(e) for e in info.value.errors] == [
        "збій 1", "збій 2", "збій 3"]
    assert flaky.calls == 3


def test_unlisted_exception_is_not_retried():
    def broken():
        raise ValueError("не повторювати")

    with pytest.raises(ValueError):
        retry(broken, 3, (ConnectionError,))


def test_single_attempt_boundary():
    assert retry(Flaky(0), 1, (ConnectionError,)) == "ok"
    with pytest.raises(RetryError):
        retry(Flaky(1), 1, (ConnectionError,))


@pytest.mark.parametrize("attempts", [0, -1, 1.5, "3", None])
def test_invalid_attempts_raise_value_error(attempts):
    with pytest.raises(ValueError):
        retry(Flaky(0), attempts, (ConnectionError,))


def test_non_callable_raises_value_error():
    with pytest.raises(ValueError):
        retry("не функція", 3, (ConnectionError,))
