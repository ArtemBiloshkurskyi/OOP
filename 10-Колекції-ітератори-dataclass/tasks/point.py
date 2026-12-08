from dataclasses import dataclass, field
from numbers import Real

DEFAULT_GROUP = "КН-21"


@dataclass(order=True)
class Point:
    """Точка: __eq__, __repr__ та порівняння за (x, y) створює dataclass."""

    x: float
    y: float

    def __post_init__(self):
        """Перевіряє, що координати є числами."""
        if not isinstance(self.x, Real) or not isinstance(self.y, Real):
            raise ValueError("Координати мають бути числами")


@dataclass
class Student:
    """Студент: ім'я, група за замовчуванням і власний список оцінок."""

    name: str
    group: str = DEFAULT_GROUP
    grades: list = field(default_factory=list)

    def __post_init__(self):
        """Перевіряє ім'я та копіює список оцінок."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.grades = list(self.grades)
