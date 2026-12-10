from shapes import Circle, Rectangle, Square


class ShapeFactory:
    """Factory (реєстр): створює фігури за назвою виду.

    Новий вид додається через register(), сама фабрика не змінюється.
    """

    def __init__(self):
        """Створює фабрику з вбудованими видами."""
        self._creators = {
            "circle": Circle,
            "rect": Rectangle,
            "square": Square,
        }

    def register(self, kind, creator):
        """Додає вид і функцію, що створює фігуру."""
        if not isinstance(kind, str) or not kind.strip():
            raise ValueError("Вид має бути непорожнім рядком")
        if not callable(creator):
            raise TypeError("Творець має бути викликаним")
        self._creators[kind] = creator

    def create(self, kind, *args):
        """Створює фігуру; невідомий вид кидає ValueError."""
        if kind not in self._creators:
            raise ValueError(f"Невідомий вид фігури: {kind!r}")
        return self._creators[kind](*args)
