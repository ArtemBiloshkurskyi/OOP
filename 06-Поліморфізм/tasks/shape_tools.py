from shape import Circle, Rectangle, Triangle


def total_area(shapes):
    """Повертає сумарну площу фігур."""
    return sum(shape.area() for shape in shapes)


def largest(shapes):
    """Повертає фігуру з найбільшою площею."""
    if not shapes:
        raise ValueError("Список фігур порожній")
    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes):
    """Повертає новий список фігур, відсортований за площею."""
    return sorted(shapes, key=lambda shape: shape.area())


def demo():
    """Показує роботу на списку фігур різних класів."""
    shapes = [Circle(1), Rectangle(3, 4), Triangle(3, 4, 5)]
    for shape in sort_by_area(shapes):
        print(shape.__class__.__name__, round(shape.area(), 2))
    print("Сумарна площа:", round(total_area(shapes), 2))
    print("Найбільша:", largest(shapes).__class__.__name__)


if __name__ == "__main__":
    demo()
