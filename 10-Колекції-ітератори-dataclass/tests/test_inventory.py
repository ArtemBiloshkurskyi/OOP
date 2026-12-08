from collections.abc import MutableMapping

import pytest

from inventory import Inventory


def make_inventory():
    return Inventory({"яблука": 5, "груші": 3})


def test_set_get_delete_len_and_iter():
    inventory = make_inventory()
    inventory["сливи"] = 7
    assert inventory["сливи"] == 7
    assert len(inventory) == 3
    del inventory["груші"]
    assert list(inventory) == ["яблука", "сливи"]


def test_total_sums_quantities():
    assert make_inventory().total() == 8
    assert Inventory().total() == 0


def test_get_pop_update_items_work_for_free():
    inventory = make_inventory()
    assert inventory.get("яблука") == 5
    assert inventory.get("немає", 0) == 0
    assert inventory.pop("груші") == 3
    assert inventory.pop("немає", None) is None
    inventory.update({"сливи": 2}, яблука=10)
    assert dict(inventory.items()) == {"яблука": 10, "сливи": 2}
    assert inventory.setdefault("абрикоси", 1) == 1


def test_equality_with_dict_and_inventory():
    assert make_inventory() == {"яблука": 5, "груші": 3}
    assert make_inventory() == make_inventory()
    assert make_inventory() != {"яблука": 5}


def test_only_mapping_core_is_implemented_by_hand():
    for name in ("get", "pop", "update", "items", "keys", "values",
                 "setdefault", "__eq__", "__contains__"):
        assert name not in vars(Inventory)
    assert isinstance(Inventory(), MutableMapping)


def test_missing_key_raises_key_error():
    inventory = make_inventory()
    with pytest.raises(KeyError):
        inventory["немає"]
    with pytest.raises(KeyError):
        inventory.pop("немає")
    with pytest.raises(KeyError):
        del inventory["немає"]


@pytest.mark.parametrize("quantity", [-1, 1.5, "3", None, True])
def test_invalid_quantity_raises_value_error(quantity):
    inventory = make_inventory()
    with pytest.raises(ValueError):
        inventory["сливи"] = quantity
    with pytest.raises(ValueError):
        inventory.update({"абрикоси": quantity})
    assert "сливи" not in inventory


def test_zero_quantity_and_invalid_sku():
    inventory = Inventory({"а": 0})
    assert inventory["а"] == 0
    for bad_sku in ("", None, 5):
        with pytest.raises(ValueError):
            inventory[bad_sku] = 1
    with pytest.raises(ValueError):
        Inventory({"б": -5})
