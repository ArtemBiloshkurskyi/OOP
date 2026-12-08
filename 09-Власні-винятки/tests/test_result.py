import pytest

from result import Result, UnwrapError, parse_int, safe_div


def test_ok_and_err_basics():
    assert Result.ok(5).is_ok()
    assert not Result.err("помилка").is_ok()
    assert Result.ok(5).unwrap() == 5


def test_map_transforms_ok_and_skips_err():
    calls = []
    assert Result.ok(2).map(lambda x: x * 3).unwrap() == 6
    failed = Result.err(ValueError("x")).map(calls.append)
    assert not failed.is_ok()
    assert calls == []


def test_unwrap_of_err_raises_the_stored_exception():
    error = ValueError("збій")
    with pytest.raises(ValueError) as info:
        Result.err(error).unwrap()
    assert info.value is error


def test_unwrap_of_err_with_plain_value_raises_unwrap_error():
    with pytest.raises(UnwrapError) as info:
        Result.err("текст").unwrap()
    assert info.value.error == "текст"


def test_unwrap_or_returns_default_only_for_err():
    assert Result.ok(1).unwrap_or(99) == 1
    assert Result.err("x").unwrap_or(99) == 99


def test_safe_div():
    assert safe_div(10, 4).unwrap() == 2.5
    assert safe_div(0, 5).unwrap() == 0
    with pytest.raises(ZeroDivisionError):
        safe_div(1, 0).unwrap()
    assert safe_div("a", 1).unwrap_or(None) is None


@pytest.mark.parametrize("text, value", [("42", 42), (" 42 ", 42),
                                         ("-7", -7), ("0", 0)])
def test_parse_int_success(text, value):
    assert parse_int(text).unwrap() == value


@pytest.mark.parametrize("text", ["", "abc", "1.5", None])
def test_parse_int_failure_returns_err(text):
    result = parse_int(text)
    assert not result.is_ok()
    with pytest.raises((ValueError, TypeError)):
        result.unwrap()


def test_results_can_be_chained():
    doubled = parse_int("21").map(lambda x: x * 2)
    assert doubled.unwrap() == 42
    assert not parse_int("x").map(lambda x: x * 2).is_ok()
