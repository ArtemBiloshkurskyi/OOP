import operator
from functools import reduce, singledispatch


@singledispatch
def describe(value):
    """Описує значення довільного типу (запасний варіант)."""
    return f"Невідомий тип: {value!r}"


@describe.register(int)
def _describe_int(value):
    """Описує ціле число."""
    return f"Ціле число: {value}"


@describe.register(float)
def _describe_float(value):
    """Описує дробове число."""
    return f"Дробове число: {value}"


@describe.register(str)
def _describe_str(value):
    """Описує рядок."""
    return f"Рядок довжиною {len(value)}"


@describe.register(list)
def _describe_list(value):
    """Описує список."""
    return f"Список, елементів: {len(value)}"


@describe.register(dict)
def _describe_dict(value):
    """Описує словник."""
    return f"Словник, ключів: {len(value)}"


class Calculator:
    """Калькулятор, що додає значення будь-яких сумісних типів."""

    @staticmethod
    def add(*args):
        """Додає числа або склеює рядки (оператор + для будь-яких типів)."""
        if not args:
            raise ValueError("Потрібен хоча б один аргумент")
        return reduce(operator.add, args)


def demo():
    """Показує describe на списку значень різних типів."""
    values = [42, 3.14, "привіт", [1, 2], {"a": 1}, None]
    for value in values:
        print(describe(value))
    print(Calculator.add(1, 2, 3), Calculator.add("а", "б", "в"))


if __name__ == "__main__":
    demo()
