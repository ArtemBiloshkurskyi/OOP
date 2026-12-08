import pytest

from components import Attacker, Health, Mover


def test_health_takes_damage():
    health = Health(10)
    health.take(3)
    assert health.hp == 7


def test_health_never_goes_below_zero():
    health = Health(10)
    health.take(10)
    assert health.hp == 0
    health.take(5)
    assert health.hp == 0


def test_zero_damage_changes_nothing():
    health = Health(10)
    health.take(0)
    assert health.hp == 10


def test_mover_moves_by_speed():
    mover = Mover(3)
    mover.move()
    mover.move()
    assert mover.position == 6
    assert Mover(0).position == 0


def test_attacker_has_damage():
    assert Attacker(5).damage == 5
    assert Attacker(0).damage == 0


def test_outside_code_cannot_set_state_directly():
    with pytest.raises(AttributeError):
        Health(10).hp = 100
    with pytest.raises(AttributeError):
        Mover(1).position = 50
    with pytest.raises(AttributeError):
        Attacker(1).damage = 99


@pytest.mark.parametrize("hp", [0, -1, "10", None])
def test_invalid_health_raises_error(hp):
    with pytest.raises(ValueError):
        Health(hp)


def test_invalid_damage_and_speed_raise_errors():
    with pytest.raises(ValueError):
        Health(10).take(-1)
    with pytest.raises(ValueError):
        Mover(-1)
    with pytest.raises(ValueError):
        Attacker("5")
