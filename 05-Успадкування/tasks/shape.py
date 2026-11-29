from numbers import Real

RECTANGLE_NAME = "Прямокутник"
SQUARE_NAME = "Квадрат"


class Shape:
    """Геометрична фігура з назвою."""

    def __init__(self, name):
        if not isinstance(name, str) or not name:
            raise ValueError("Назва фігури не може бути порожньою")
        self.name = name

    def area(self):
        """Повертає площу; кожна фігура обчислює її сама."""
        raise NotImplementedError("Площа залежить від виду фігури")

    def describe(self):
        """Повертає назву та площу, використовуючи area() нащадка."""
        return f"{self.name}: площа {self.area()}"


class Rectangle(Shape):
    """Прямокутник із шириною та висотою."""

    def __init__(self, width, height, name=RECTANGLE_NAME):
        super().__init__(name)
        for side in (width, height):
            if not isinstance(side, Real) or side <= 0:
                raise ValueError("Сторони мають бути додатними числами")
        self.width = width
        self.height = height

    def area(self):
        """Повертає площу прямокутника."""
        return self.width * self.height


class Square(Rectangle):
    """Квадрат: прямокутник з однаковими сторонами."""

    def __init__(self, side):
        super().__init__(side, side, SQUARE_NAME)
