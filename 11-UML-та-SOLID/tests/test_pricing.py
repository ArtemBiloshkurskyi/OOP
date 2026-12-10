import pytest

from employee_discount import EmployeeDiscount
from pricing import PriceCalculator, default_discounts

KINDS = ["regular", "vip", "student"]


def legacy_price(kind, amount):
    """Старий ланцюжок if/elif; еталон поведінки."""
    if kind == "regular":
        return amount
    if kind == "vip":
        return amount * 0.8
    if kind == "student":
        return amount * 0.9
    raise ValueError("Невідомий тип")


@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("amount", [0, 1, 100, 99.99])
def test_behavior_is_preserved(kind, amount):
    calculator = PriceCalculator(default_discounts())
    assert calculator.price(kind, amount) == pytest.approx(
        legacy_price(kind, amount))


def test_employee_added_without_changing_existing_code():
    discounts = default_discounts()
    discounts["employee"] = EmployeeDiscount()
    calculator = PriceCalculator(discounts)
    assert calculator.price("employee", 100) == 70
    assert calculator.price("vip", 100) == 80


def test_unknown_kind():
    with pytest.raises(ValueError):
        PriceCalculator(default_discounts()).price("guest", 100)


def test_negative_amount():
    with pytest.raises(ValueError):
        PriceCalculator(default_discounts()).price("vip", -1)


def test_default_discounts_not_shared():
    first, second = default_discounts(), default_discounts()
    first["x"] = EmployeeDiscount()
    assert "x" not in second
