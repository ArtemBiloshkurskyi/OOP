class Bag:
    """Мультимножина: рахує, скільки разів зустрічається кожен елемент."""

    def __init__(self, items=()):
        self._counts = {}
        try:
            for item in items:
                self[item] += 1
        except TypeError as error:
            raise ValueError("Очікується набір хешованих елементів") from error

    def __getitem__(self, item):
        return self._counts.get(item, 0)

    def __setitem__(self, item, count):
        if not isinstance(count, int) or count < 0:
            raise ValueError("Кількість має бути цілим числом >= 0")
        if count == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self):
        return sum(self._counts.values())

    def __contains__(self, item):
        return self[item] > 0

    def __iter__(self):
        for item, count in self._counts.items():
            yield from [item] * count

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        result = Bag(self)
        for item, count in other._counts.items():
            result[item] += count
        return result

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    def __repr__(self):
        return f"Bag({list(self)!r})"

    def __str__(self):
        pairs = (f"{item}: {count}" for item, count in self._counts.items())
        return "{" + ", ".join(pairs) + "}"
