import pytest

from calendar_tools import Calendar
from stats import Stats
from text_tools import TextTools


def test_stats():
    assert Stats([1, 2, 3]).mean() == 2
    assert Stats([3, 1, 2]).median() == 2
    assert Stats([1, 2, 3, 4]).median() == 2.5


@pytest.mark.parametrize("values", [[], ["a"], [1, "2"]])
def test_stats_invalid(values):
    with pytest.raises(ValueError):
        Stats(values)


def test_text_tools():
    assert TextTools("Hello  World!").slugify() == "hello-world"
    assert TextTools("a b  c").word_count() == 3
    assert TextTools("").word_count() == 0


def test_text_invalid():
    with pytest.raises(ValueError):
        TextTools(5)


@pytest.mark.parametrize("year, leap", [(2024, True), (2023, False),
                                        (1900, False), (2000, True)])
def test_is_leap(year, leap):
    assert Calendar(year).is_leap() is leap


def test_days_in_month():
    assert Calendar(2024).days_in_month(2) == 29
    assert Calendar(2023).days_in_month(2) == 28
    assert Calendar(2023).days_in_month(12) == 31


@pytest.mark.parametrize("month", [0, 13, "1"])
def test_month_invalid(month):
    with pytest.raises(ValueError):
        Calendar(2024).days_in_month(month)


@pytest.mark.parametrize("year", [0, -1, "2024"])
def test_year_invalid(year):
    with pytest.raises(ValueError):
        Calendar(year)
