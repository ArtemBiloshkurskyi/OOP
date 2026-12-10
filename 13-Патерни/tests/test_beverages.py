import pytest

from beverages import Beverage, Caramel, Espresso, Milk, Sugar, Tea


def test_base_beverages():
    assert Espresso().cost() == 50
    assert Tea().description() == "Tea"


def test_arbitrary_order():
    first = Sugar(Milk(Espresso()))
    second = Milk(Sugar(Espresso()))
    assert first.description() == "Espresso, Milk, Sugar"
    assert second.description() == "Espresso, Sugar, Milk"
    assert first.cost() == second.cost() == 65


def test_double_sugar():
    drink = Sugar(Sugar(Tea()))
    assert drink.description() == "Tea, Sugar, Sugar"
    assert drink.cost() == 40


def test_all_condiments():
    drink = Caramel(Milk(Sugar(Espresso())))
    assert drink.cost() == 80
    assert isinstance(drink, Beverage)


def test_new_condiment_without_changing_existing_code():
    from beverages import Condiment

    class Cream(Condiment):
        NAME = "Cream"
        PRICE = 12

    assert Cream(Tea()).cost() == 42
    assert Cream(Tea()).description() == "Tea, Cream"


def test_decorator_requires_beverage():
    with pytest.raises(TypeError):
        Milk("кава")
