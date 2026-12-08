from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Склад «sku - кількість»; решту методів дає MutableMapping."""

    def __init__(self, data=()):
        """Створює склад; початкові дані проходять ту саму перевірку."""
        self._stock = {}
        self.update(data)

    def __getitem__(self, sku):
        """Повертає кількість за sku."""
        return self._stock[sku]

    def __setitem__(self, sku, quantity):
        """Записує кількість; вона має бути невід'ємним цілим числом."""
        if not isinstance(sku, str) or not sku:
            raise ValueError("sku має бути непорожнім рядком")
        valid = isinstance(quantity, int) and not isinstance(quantity, bool)
        if not valid or quantity < 0:
            raise ValueError("Кількість має бути невід'ємним цілим числом")
        self._stock[sku] = quantity

    def __delitem__(self, sku):
        """Видаляє позицію зі складу."""
        del self._stock[sku]

    def __iter__(self):
        """Повертає ітератор по sku."""
        return iter(self._stock)

    def __len__(self):
        """Повертає кількість позицій."""
        return len(self._stock)

    def __repr__(self):
        """Повертає зрозумілий запис складу."""
        return f"Inventory({self._stock!r})"

    def total(self):
        """Повертає загальну кількість одиниць товару."""
        return sum(self._stock.values())
