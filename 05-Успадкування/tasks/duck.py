class Mover:
    """Базовий клас істоти, що вміє пересуватися."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name = name.strip()

    def move(self):
        """Повертає порожній список: кінець ланцюжка способів руху."""
        return []


class Flyer(Mover):
    """Вміє літати."""

    def move(self):
        """Додає «літає» до способів руху з ланцюжка super()."""
        return ["літає"] + super().move()


class Swimmer(Mover):
    """Вміє плавати."""

    def move(self):
        """Додає «плаває» до способів руху з ланцюжка super()."""
        return ["плаває"] + super().move()


class Walker(Mover):
    """Вміє ходити."""

    def move(self):
        """Додає «ходить» до способів руху з ланцюжка super()."""
        return ["ходить"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: літає, плаває і ходить (множинне успадкування)."""


def show_mro(cls):
    """Повертає назви класів у порядку MRO."""
    return [klass.__name__ for klass in cls.__mro__]
