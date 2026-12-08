import pytest

from components import Attacker, Health, Mover
from entity import Entity, Orc, Rock, Tower, attack


def test_entities_are_built_from_their_own_components():
    orc, tower, rock = Orc(10, 2, 3), Tower(20, 5), Rock(8)
    assert [orc.has(k) for k in (Health, Mover, Attacker)] == [True] * 3
    assert [tower.has(k) for k in (Health, Mover, Attacker)] == [
        True, False, True]
    assert [rock.has(k) for k in (Health, Mover, Attacker)] == [
        True, False, False]


def test_attack_reduces_target_health():
    orc, tower = Orc(10, 2, 3), Tower(20, 5)
    assert attack(tower, orc) == 5
    assert orc.get(Health).hp == 5
    assert tower.get(Health).hp == 20


def test_attack_can_destroy_target():
    rock = Rock(8)
    assert attack(Tower(1, 8), rock) == 0
    assert attack(Tower(1, 8), rock) == 0


def test_attacker_without_attacker_component_cannot_attack():
    with pytest.raises(ValueError):
        attack(Rock(5), Orc(10, 1, 1))


def test_target_without_health_cannot_be_attacked():
    ghost = Entity(Attacker(1))
    with pytest.raises(ValueError):
        attack(Orc(10, 1, 1), ghost)


def test_attack_rejects_non_entities():
    with pytest.raises(TypeError):
        attack("орк", Rock(5))
    with pytest.raises(TypeError):
        attack(Orc(10, 1, 1), None)


def test_entities_do_not_share_components():
    first, second = Orc(10, 1, 1), Orc(10, 1, 1)
    attack(Tower(5, 4), first)
    assert second.get(Health).hp == 10


def test_entity_rejects_duplicate_components_and_missing_get():
    with pytest.raises(ValueError):
        Entity(Health(1), Health(2))
    with pytest.raises(KeyError):
        Rock(5).get(Attacker)


def test_invalid_entity_parameters_raise_error():
    with pytest.raises(ValueError):
        Orc(0, 1, 1)
    with pytest.raises(ValueError):
        Tower(10, -1)
    with pytest.raises(ValueError):
        Rock("5")
