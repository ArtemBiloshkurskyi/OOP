import dataclasses

import pytest

from pizza import Pizza, PizzaBuilder, PizzaDirector


def test_builder_builds_pizza():
    pizza = (PizzaBuilder().size("large").sauce("tomato")
             .topping("ham").topping("cheese").build())
    assert pizza == Pizza("large", "tomato", ("ham", "cheese"))


def test_pizza_is_immutable():
    pizza = PizzaBuilder().size("small").sauce("white").build()
    with pytest.raises(dataclasses.FrozenInstanceError):
        pizza.size = "large"
    assert pizza.toppings == ()


def test_build_requires_size_and_sauce():
    with pytest.raises(ValueError):
        PizzaBuilder().sauce("tomato").build()
    with pytest.raises(ValueError):
        PizzaBuilder().size("small").build()
    with pytest.raises(ValueError):
        PizzaBuilder().build()


@pytest.mark.parametrize("size", ["huge", "", None])
def test_invalid_size(size):
    with pytest.raises(ValueError):
        PizzaBuilder().size(size)


@pytest.mark.parametrize("method", ["sauce", "topping"])
def test_empty_text_rejected(method):
    with pytest.raises(ValueError):
        getattr(PizzaBuilder(), method)("  ")


def test_director_ready_recipes():
    director = PizzaDirector()
    margherita = director.make("margherita")
    assert margherita.size == "medium"
    assert "mozzarella" in margherita.toppings
    assert director.make("pepperoni").size == "large"


def test_director_unknown_recipe():
    with pytest.raises(ValueError):
        PizzaDirector().make("hawaiian")


def test_new_recipe_without_changing_director():
    recipes = {"plain": ("small", "white", ())}
    assert PizzaDirector(recipes=recipes).make("plain") == Pizza(
        "small", "white", ())


def test_director_uses_any_builder():
    class LoudBuilder(PizzaBuilder):
        def sauce(self, value):
            return super().sauce(value.upper())

    pizza = PizzaDirector(builder_factory=LoudBuilder).make("margherita")
    assert pizza.sauce == "TOMATO"
