import pytest

from shipping import Address, City, Customer, Shipping


def make_customer(city):
    return Customer("Оля", Address("Шевченка 1", City(city)))


def test_local_cost():
    assert Shipping().cost(make_customer("Київ")) == 50


def test_regional_cost():
    assert Shipping().cost(make_customer("Львів")) == 100


def test_customer_delegates_city_name():
    assert make_customer("Львів").city_name() == "Львів"


def test_shipping_works_with_any_object():
    class Fake:
        def city_name(self):
            return "Київ"

    assert Shipping().cost(Fake()) == 50
    assert Shipping().cost(Fake()) != 100


def test_invalid_types():
    with pytest.raises(TypeError):
        Address("a", "Київ")
    with pytest.raises(TypeError):
        Customer("Оля", "адреса")


@pytest.mark.parametrize("name", ["", "  ", 5])
def test_invalid_city(name):
    with pytest.raises(ValueError):
        City(name)
