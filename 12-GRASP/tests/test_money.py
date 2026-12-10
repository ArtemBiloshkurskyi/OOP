import pytest

from money import CachedRates, FixedRates, Money, RateProvider

RATES = {("USD", "UAH"): 40, ("UAH", "USD"): 0.025}


def test_convert_with_fixed_rates():
    result = Money(10, "USD").convert("UAH", FixedRates(RATES))
    assert result == Money(400, "UAH")
    assert result.currency == "UAH"


def test_convert_same_currency():
    money = Money(10, "USD")
    assert money.convert("USD", FixedRates(RATES)) == money


def test_cached_rates_count_source_calls():
    cached = CachedRates(FixedRates(RATES))
    money = Money(10, "USD")
    assert money.convert("UAH", cached) == Money(400, "UAH")
    assert money.convert("UAH", cached) == Money(400, "UAH")
    assert cached.source_calls == 1
    Money(1, "UAH").convert("USD", cached)
    assert cached.source_calls == 2


def test_client_code_unchanged_for_any_provider():
    class Constant(RateProvider):
        def rate(self, from_code, to_code):
            return 2

    assert Money(3, "A").convert("B", Constant()) == Money(6, "B")
    assert Money(3, "A").convert("B", FixedRates({("A", "B"): 2})) == \
        Money(6, "B")


def test_rounding():
    provider = FixedRates({("A", "B"): 0.3333})
    assert Money(1, "A").convert("B", provider).amount == 0.33


def test_missing_rate():
    with pytest.raises(ValueError):
        Money(1, "USD").convert("EUR", FixedRates(RATES))


def test_invalid_inputs():
    with pytest.raises(TypeError):
        Money(1, "USD").convert("UAH", "провайдер")
    with pytest.raises(TypeError):
        CachedRates("джерело")
    with pytest.raises(ValueError):
        FixedRates([])
    with pytest.raises(ValueError):
        Money(-1, "USD")
    with pytest.raises(ValueError):
        Money(1, "")
