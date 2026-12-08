from abc import ABC, abstractmethod
from numbers import Real

CAR_SPEED = 180
BICYCLE_SPEED = 25
PLANE_SPEED = 900


class Vehicle(ABC):
    """Транспорт: абстрактна max_speed і готовий метод travel_time(km)."""

    @property
    @abstractmethod
    def max_speed(self):
        """Повертає максимальну швидкість у км/год."""

    def travel_time(self, km):
        """Повертає час у дорозі (години) для відстані km."""
        if not isinstance(km, Real) or km < 0:
            raise ValueError("Відстань має бути числом >= 0")
        return km / self.max_speed


class Car(Vehicle):
    """Автомобіль."""

    @property
    def max_speed(self):
        """Повертає швидкість автомобіля."""
        return CAR_SPEED


class Bicycle(Vehicle):
    """Велосипед."""

    @property
    def max_speed(self):
        """Повертає швидкість велосипеда."""
        return BICYCLE_SPEED


class Plane(Vehicle):
    """Літак."""

    @property
    def max_speed(self):
        """Повертає швидкість літака."""
        return PLANE_SPEED


def demo():
    """Показує час у дорозі для різних видів транспорту."""
    for vehicle in (Car(), Bicycle(), Plane()):
        hours = vehicle.travel_time(900)
        print(vehicle.__class__.__name__, vehicle.max_speed, round(hours, 1))
    try:
        Vehicle()
    except TypeError as error:
        print("Vehicle() заборонено:", error)


if __name__ == "__main__":
    demo()
