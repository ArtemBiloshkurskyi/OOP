from numbers import Real


def _ensure_non_negative(value, name):
    """Перевіряє, що значення є числом >= 0."""
    if not isinstance(value, Real) or value < 0:
        raise ValueError(f"{name} має бути числом >= 0")


class Health:
    """Компонент здоров'я (частина композиції Entity); стан міняє take()."""

    def __init__(self, hp):
        """Створює компонент; здоров'я має бути додатним."""
        if not isinstance(hp, Real) or hp <= 0:
            raise ValueError("Здоров'я має бути додатним числом")
        self._hp = hp

    @property
    def hp(self):
        """Повертає поточне здоров'я (лише читання)."""
        return self._hp

    def take(self, damage):
        """Отримує шкоду; здоров'я не опускається нижче нуля."""
        _ensure_non_negative(damage, "Шкода")
        self._hp = max(self._hp - damage, 0)


class Mover:
    """Компонент руху (частина композиції Entity): швидкість і позиція."""

    def __init__(self, speed):
        """Створює компонент зі швидкістю >= 0."""
        _ensure_non_negative(speed, "Швидкість")
        self._speed = speed
        self._position = 0

    @property
    def position(self):
        """Повертає позицію (лише читання)."""
        return self._position

    def move(self):
        """Робить один крок на відстань, що дорівнює швидкості."""
        self._position += self._speed


class Attacker:
    """Компонент атаки (частина композиції Entity) зі шкодою."""

    def __init__(self, damage):
        """Створює компонент зі шкодою >= 0."""
        _ensure_non_negative(damage, "Шкода")
        self._damage = damage

    @property
    def damage(self):
        """Повертає шкоду (лише читання)."""
        return self._damage
