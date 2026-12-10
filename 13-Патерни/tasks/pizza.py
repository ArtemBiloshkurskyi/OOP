from dataclasses import dataclass

SIZES = ("small", "medium", "large")


@dataclass(frozen=True)
class Pizza:
    """Незмінна готова піца, результат Builder."""

    size: str
    sauce: str
    toppings: tuple


class PizzaBuilder:
    """Builder: збирає піцу крок за кроком і перевіряє обов'язкове."""

    def __init__(self):
        """Створює порожній будівельник."""
        self._size = None
        self._sauce = None
        self._toppings = []

    def size(self, value):
        """Задає розмір (small, medium, large)."""
        if value not in SIZES:
            raise ValueError(f"Розмір має бути одним із {SIZES}")
        self._size = value
        return self

    def sauce(self, value):
        """Задає соус."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Соус не може бути порожнім")
        self._sauce = value.strip()
        return self

    def topping(self, value):
        """Додає начинку."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Начинка не може бути порожньою")
        self._toppings.append(value.strip())
        return self

    def build(self):
        """Повертає незмінну піцу; без розміру чи соусу кидає ValueError."""
        if self._size is None or self._sauce is None:
            raise ValueError("Обов'язкові параметри: розмір і соус")
        return Pizza(self._size, self._sauce, tuple(self._toppings))


def default_recipes():
    """Повертає новий словник готових рецептів."""
    return {
        "margherita": ("medium", "tomato", ("mozzarella", "basil")),
        "pepperoni": ("large", "tomato", ("mozzarella", "pepperoni")),
    }


class PizzaDirector:
    """Builder (Director): знає готові рецепти й керує будівельником."""

    def __init__(self, builder_factory=PizzaBuilder, recipes=None):
        """Приймає створювач будівельників і словник рецептів."""
        self._builder_factory = builder_factory
        self._recipes = dict(recipes or default_recipes())

    def make(self, name):
        """Готує піцу за рецептом; невідомий рецепт кидає ValueError."""
        if name not in self._recipes:
            raise ValueError(f"Невідомий рецепт: {name!r}")
        size, sauce, toppings = self._recipes[name]
        builder = self._builder_factory().size(size).sauce(sauce)
        for topping in toppings:
            builder.topping(topping)
        return builder.build()
