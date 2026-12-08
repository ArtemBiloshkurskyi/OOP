import pytest

from character import Archer, Character, Mage, Warrior, battle


def test_warrior_always_deals_same_damage():
    assert Warrior("Конан").attack() == 10


def test_mage_spends_mana_then_hits_weakly():
    mage = Mage("Мерлін", mana=10)
    assert mage.attack() == 15
    assert mage.mana == 0
    assert mage.attack() == 1
    assert mage.mana == 0


def test_archer_miss_is_decided_by_dice():
    assert Archer("Робін", lambda: 0.9).attack() == 8
    assert Archer("Робін", lambda: 0.1).attack() == 0
    assert Archer("Робін", lambda: 0.3).attack() == 8


def test_battle_counts_rounds():
    assert battle([Warrior("А")], 25) == 3
    assert battle([Warrior("А")], 10) == 1
    team = [Warrior("А"), Archer("Б", lambda: 0.9)]
    assert battle(team, 18) == 1
    assert battle([Warrior("А"), Archer("Б", lambda: 0.9)], 19) == 2


def test_battle_with_mage_running_out_of_mana():
    assert battle([Mage("М", mana=10)], 20) == 6


def test_team_of_different_classes_shares_interface():
    team = [Warrior("А"), Mage("Б"), Archer("В", lambda: 0.9)]
    for member in team:
        assert isinstance(member, Character)
    assert battle(team, 33) == 1


def test_team_that_cannot_win_raises_error():
    team = [Archer("А", lambda: 0.0)]
    with pytest.raises(RuntimeError):
        battle(team, 10, max_rounds=5)


@pytest.mark.parametrize("hp", [0, -5, "10", None])
def test_invalid_hp_raises_error(hp):
    with pytest.raises(ValueError):
        battle([Warrior("А")], hp)


def test_invalid_team_and_characters_raise_errors():
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(ValueError):
        Warrior("")
    with pytest.raises(ValueError):
        Mage("М", mana=-1)
    with pytest.raises(ValueError):
        Mage("М", mana=1.5)
    with pytest.raises(ValueError):
        Archer("А", dice=5)


def test_base_character_cannot_attack():
    with pytest.raises(NotImplementedError):
        Character("А").attack()
