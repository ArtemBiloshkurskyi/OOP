from numbers import Real


def _ensure_non_negative(value, name):
    """Перевіряє, що value є невід'ємним числом."""
    if not isinstance(value, Real) or value < 0:
        raise ValueError(f"{name} має бути числом >= 0")


class Item:
    """Предмет з назвою та вагою."""

    def __init__(self, name, weight):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва предмета не може бути порожньою")
        _ensure_non_negative(weight, "Вага")
        self.name = name.strip()
        self.weight = weight

    def describe(self):
        """Повертає назву та вагу предмета."""
        return f"{self.name} ({self.weight} кг)"


class Weapon(Item):
    """Зброя зі шкодою."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        _ensure_non_negative(damage, "Шкода")
        self.damage = damage

    def describe(self):
        """Доповнює опис предмета шкодою."""
        return f"{super().describe()}, шкода {self.damage}"


class Potion(Item):
    """Зілля з лікуванням."""

    def __init__(self, name, weight, healing):
        super().__init__(name, weight)
        _ensure_non_negative(healing, "Лікування")
        self.healing = healing

    def describe(self):
        """Доповнює опис предмета лікуванням."""
        return f"{super().describe()}, лікування {self.healing}"


class Armor(Item):
    """Броня із захистом."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        _ensure_non_negative(defense, "Захист")
        self.defense = defense

    def describe(self):
        """Доповнює опис предмета захистом."""
        return f"{super().describe()}, захист {self.defense}"


class Inventory:
    """Інвентар гравця: набір предметів."""

    def __init__(self):
        self._items = []

    def add(self, item):
        """Додає предмет в інвентар."""
        if not isinstance(item, Item):
            raise ValueError("Можна додавати лише предмети")
        self._items.append(item)

    def total_weight(self):
        """Повертає сумарну вагу всіх предметів."""
        return sum(item.weight for item in self._items)

    def of_type(self, item_type):
        """Повертає предмети заданого типу (через isinstance)."""
        if not isinstance(item_type, type):
            raise ValueError("Очікується клас предмета")
        return [item for item in self._items if isinstance(item, item_type)]

    def strongest_weapon(self):
        """Повертає зброю з найбільшою шкодою."""
        weapons = self.of_type(Weapon)
        if not weapons:
            raise ValueError("В інвентарі немає зброї")
        return max(weapons, key=lambda weapon: weapon.damage)
