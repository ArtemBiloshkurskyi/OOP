from numbers import Real


class ReprMixin:
    """Домішок: автоматичний __repr__ за атрибутами об'єкта."""

    def __repr__(self):
        fields = ", ".join(
            f"{name}={value!r}" for name, value in vars(self).items())
        return f"{type(self).__name__}({fields})"


class EqMixin:
    """Домішок: рівність об'єктів за значеннями їхніх атрибутів."""

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)


class Point(ReprMixin, EqMixin):
    """Точка на площині."""

    def __init__(self, x, y):
        super().__init__()
        if not isinstance(x, Real) or not isinstance(y, Real):
            raise ValueError("Координати мають бути числами")
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Книга з назвою, автором і кількістю сторінок."""

    def __init__(self, title, author, pages):
        super().__init__()
        if not title or not author:
            raise ValueError("Назва й автор не можуть бути порожніми")
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Кількість сторінок має бути додатною")
        self.title = title
        self.author = author
        self.pages = pages
