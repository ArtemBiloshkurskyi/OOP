import pytest

from animal import Animal, Cat, Cow, Dog


def test_each_animal_has_its_own_sound():
    assert Dog("Рекс").speak() == "Гав!"
    assert Cat("Мурка").speak() == "Няв!"
    assert Cow("Зірка").speak() == "Му!"


def test_intro_uses_speak_of_subclass():
    assert Dog("Рекс").intro() == "Рекс каже: Гав!"
    assert Cat("Мурка").intro() == "Мурка каже: Няв!"
    assert Animal("Невідома").intro() == "Невідома каже: ..."


def test_isinstance_checks():
    dog = Dog("Рекс")
    assert isinstance(dog, Dog)
    assert isinstance(dog, Animal)
    assert not isinstance(dog, Cat)
    assert not isinstance(Animal("Тварина"), Dog)
    assert issubclass(Cow, Animal)


def test_subclass_uses_parent_constructor():
    assert Dog("  Рекс ").name == "Рекс"


def test_polymorphism_in_list():
    animals = [Dog("А"), Cat("Б"), Cow("В")]
    assert [animal.speak() for animal in animals] == ["Гав!", "Няв!", "Му!"]


@pytest.mark.parametrize("name", ["", "   ", None, 5])
def test_invalid_name_raises_error(name):
    for animal_class in (Animal, Dog, Cat, Cow):
        with pytest.raises(ValueError):
            animal_class(name)
