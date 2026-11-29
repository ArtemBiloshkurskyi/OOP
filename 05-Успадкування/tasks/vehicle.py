from numbers import Real

UNKNOWN_WHEELS = 0
CAR_WHEELS = 4
BIKE_WHEELS = 2
TRUCK_WHEELS = 6


def _ensure_non_negative(value, name):
    """Перевіряє, що value є невід'ємним числом."""
    if not isinstance(value, Real) or value < 0:
        raise ValueError(f"{name} має бути числом >= 0")


class Vehicle:
    """Транспортний засіб з маркою та швидкістю."""

    def __init__(self, brand, speed):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("Марка не може бути порожньою")
        _ensure_non_negative(speed, "Швидкість")
        self.brand = brand.strip()
        self.speed = speed

    def wheels(self):
        """Повертає кількість коліс (для невідомого типу це 0)."""
        return UNKNOWN_WHEELS

    def describe(self):
        """Повертає опис засобу з маркою, швидкістю та колесами."""
        return f"{self.brand}, {self.speed} км/год, коліс: {self.wheels()}"


class Car(Vehicle):
    """Легковий автомобіль із чотирма колесами."""

    def wheels(self):
        """Повертає 4."""
        return CAR_WHEELS

    def describe(self):
        """Доповнює опис батька словом «Легковик»."""
        return f"Легковик: {super().describe()}"


class Bike(Vehicle):
    """Велосипед із двома колесами."""

    def wheels(self):
        """Повертає 2."""
        return BIKE_WHEELS

    def describe(self):
        """Доповнює опис батька словом «Велосипед»."""
        return f"Велосипед: {super().describe()}"


class Truck(Vehicle):
    """Вантажівка із шістьма колесами та вантажопідйомністю."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)
        _ensure_non_negative(capacity, "Вантажопідйомність")
        self.capacity = capacity

    def wheels(self):
        """Повертає 6."""
        return TRUCK_WHEELS

    def describe(self):
        """Доповнює опис батька вантажопідйомністю."""
        base = super().describe()
        return f"Вантажівка: {base}, вантажопідйомність {self.capacity} т"
