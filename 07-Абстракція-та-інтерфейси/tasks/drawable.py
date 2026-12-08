from numbers import Real
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Протокол: усе, що має draw(), є Drawable без успадкування."""

    def draw(self):
        """Повертає рядок із зображенням об'єкта."""


class Circle:
    """Коло; не успадковує Drawable, але відповідає протоколу."""

    def __init__(self, radius):
        """Створює коло; радіус має бути додатним."""
        if not isinstance(radius, Real) or radius <= 0:
            raise ValueError("Радіус має бути додатним числом")
        self.radius = radius

    def draw(self):
        """Повертає зображення кола."""
        return f"Коло радіусом {self.radius}"


class Label:
    """Підпис; не успадковує Drawable, але відповідає протоколу."""

    def __init__(self, text):
        """Створює підпис; текст не може бути порожнім."""
        if not isinstance(text, str) or not text:
            raise ValueError("Текст не може бути порожнім")
        self.text = text

    def draw(self):
        """Повертає зображення підпису."""
        return f"Підпис: {self.text}"


def render_all(items):
    """Малює лише ті об'єкти, що відповідають протоколу Drawable."""
    if not isinstance(items, (list, tuple)):
        raise ValueError("Очікується список об'єктів")
    return [item.draw() for item in items if isinstance(item, Drawable)]


def demo():
    """Показує малювання об'єктів без спільного предка."""
    for line in render_all([Circle(2), Label("Привіт"), 42, "рядок"]):
        print(line)
    try:
        Drawable()
    except TypeError as error:
        print("Drawable() заборонено:", error)


if __name__ == "__main__":
    demo()
