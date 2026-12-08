from components import Attacker, Health, Mover


class Entity:
    """Композиція: сутність складається з набору компонентів."""

    def __init__(self, *components):
        """Зберігає компоненти за їхніми класами; дублікати заборонені."""
        self._components = {}
        for component in components:
            kind = component.__class__
            if kind in self._components:
                raise ValueError("Компонент цього виду вже є")
            self._components[kind] = component

    def has(self, kind):
        """Повертає True, якщо є компонент виду kind."""
        return kind in self._components

    def get(self, kind):
        """Повертає компонент виду kind або кидає KeyError."""
        return self._components[kind]


class Orc(Entity):
    """Композиція: орк сам створює Health, Mover і Attacker."""

    def __init__(self, hp, speed, damage):
        """Створює орка з трьома компонентами."""
        super().__init__(Health(hp), Mover(speed), Attacker(damage))


class Tower(Entity):
    """Композиція: вежа сама створює Health і Attacker."""

    def __init__(self, hp, damage):
        """Створює вежу з двома компонентами."""
        super().__init__(Health(hp), Attacker(damage))


class Rock(Entity):
    """Композиція: камінь сам створює лише Health."""

    def __init__(self, hp):
        """Створює камінь з одним компонентом."""
        super().__init__(Health(hp))


def attack(attacker, target):
    """Атакує: attacker має мати Attacker, target має мати Health."""
    if not (isinstance(attacker, Entity) and isinstance(target, Entity)):
        raise TypeError("Очікуються об'єкти Entity")
    if not (attacker.has(Attacker) and target.has(Health)):
        raise ValueError("Атакувати може лише Attacker, ціль має мати Health")
    health = target.get(Health)
    health.take(attacker.get(Attacker).damage)
    return health.hp
