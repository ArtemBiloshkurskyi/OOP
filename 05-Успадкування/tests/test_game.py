import pytest

from game import Armor, Inventory, Item, Potion, Weapon


def make_inventory():
    inventory = Inventory()
    inventory.add(Weapon("Меч", 5, 30))
    inventory.add(Weapon("Лук", 2, 20))
    inventory.add(Potion("Зілля", 1, 50))
    inventory.add(Armor("Щит", 8, 15))
    return inventory


def test_total_weight_sums_all_items():
    assert make_inventory().total_weight() == 16


def test_of_type_uses_isinstance():
    inventory = make_inventory()
    assert [item.name for item in inventory.of_type(Weapon)] == [
        "Меч", "Лук"]
    assert [item.name for item in inventory.of_type(Potion)] == ["Зілля"]
    assert len(inventory.of_type(Item)) == 4


def test_strongest_weapon():
    assert make_inventory().strongest_weapon().name == "Меч"


def test_empty_inventory_boundaries():
    inventory = Inventory()
    assert inventory.total_weight() == 0
    assert inventory.of_type(Weapon) == []
    with pytest.raises(ValueError):
        inventory.strongest_weapon()


def test_inventory_without_weapons_has_no_strongest():
    inventory = Inventory()
    inventory.add(Potion("Зілля", 1, 50))
    with pytest.raises(ValueError):
        inventory.strongest_weapon()


def test_describe_extends_parent_description():
    assert Item("Ключ", 1).describe() == "Ключ (1 кг)"
    assert Weapon("Меч", 5, 30).describe() == "Меч (5 кг), шкода 30"
    assert Potion("Зілля", 1, 50).describe() == "Зілля (1 кг), лікування 50"
    assert Armor("Щит", 8, 15).describe() == "Щит (8 кг), захист 15"


def test_isinstance_checks():
    sword = Weapon("Меч", 5, 30)
    assert isinstance(sword, Weapon) and isinstance(sword, Item)
    assert not isinstance(sword, Potion)
    assert issubclass(Armor, Item)


def test_subclass_uses_parent_constructor():
    armor = Armor("  Щит ", 8, 15)
    assert (armor.name, armor.weight, armor.defense) == ("Щит", 8, 15)


def test_invalid_values_raise_error():
    with pytest.raises(ValueError):
        Item("", 1)
    with pytest.raises(ValueError):
        Item("Ключ", -1)
    with pytest.raises(ValueError):
        Weapon("Меч", 5, -1)
    with pytest.raises(ValueError):
        Potion("Зілля", "1", 50)
    with pytest.raises(ValueError):
        Armor("Щит", 8, None)


def test_inventory_rejects_wrong_input():
    inventory = Inventory()
    with pytest.raises(ValueError):
        inventory.add("меч")
    with pytest.raises(ValueError):
        inventory.of_type("Weapon")
