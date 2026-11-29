import pytest

from duck import Duck, Flyer, Mover, Swimmer, Walker, show_mro


def test_each_class_moves_in_its_own_way():
    assert Flyer("Орел").move() == ["літає"]
    assert Swimmer("Риба").move() == ["плаває"]
    assert Walker("Кіт").move() == ["ходить"]
    assert Mover("Камінь").move() == []


def test_duck_moves_in_all_ways_in_mro_order():
    assert Duck("Дональд").move() == ["літає", "плаває", "ходить"]


def test_mro_order():
    assert show_mro(Duck) == [
        "Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]
    assert show_mro(Flyer) == ["Flyer", "Mover", "object"]


def test_isinstance_checks():
    duck = Duck("Дональд")
    assert isinstance(duck, Flyer)
    assert isinstance(duck, Swimmer)
    assert isinstance(duck, Walker)
    assert isinstance(duck, Mover)
    assert not isinstance(Flyer("Орел"), Swimmer)


def test_duck_uses_parent_constructor_through_mro():
    assert Duck("  Дональд ").name == "Дональд"


@pytest.mark.parametrize("name", ["", "   ", None, 5])
def test_invalid_name_raises_error(name):
    for mover_class in (Mover, Flyer, Duck):
        with pytest.raises(ValueError):
            mover_class(name)
