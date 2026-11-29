import pytest

from vehicle import Bike, Car, Truck, Vehicle


def test_wheels_of_each_vehicle():
    assert Vehicle("Невідомий", 10).wheels() == 0
    assert Car("Toyota", 180).wheels() == 4
    assert Bike("Giant", 25).wheels() == 2
    assert Truck("MAN", 90, 20).wheels() == 6


def test_describe_extends_parent_description():
    assert Car("Toyota", 180).describe() == (
        "Легковик: Toyota, 180 км/год, коліс: 4")
    assert Bike("Giant", 25).describe() == (
        "Велосипед: Giant, 25 км/год, коліс: 2")
    assert Truck("MAN", 90, 20).describe() == (
        "Вантажівка: MAN, 90 км/год, коліс: 6, вантажопідйомність 20 т")


def test_truck_calls_parent_constructor():
    truck = Truck("MAN", 90, 20)
    assert (truck.brand, truck.speed, truck.capacity) == ("MAN", 90, 20)


def test_isinstance_checks():
    truck = Truck("MAN", 90, 20)
    assert isinstance(truck, Truck) and isinstance(truck, Vehicle)
    assert not isinstance(truck, Car)
    assert issubclass(Bike, Vehicle)


def test_zero_speed_and_capacity_are_allowed():
    assert Truck("MAN", 0, 0).speed == 0


@pytest.mark.parametrize("brand, speed", [("", 10), ("MAN", -1),
                                          ("MAN", "10"), (None, 10)])
def test_invalid_vehicle_raises_error(brand, speed):
    with pytest.raises(ValueError):
        Car(brand, speed)


def test_invalid_capacity_raises_error():
    with pytest.raises(ValueError):
        Truck("MAN", 90, -5)
    with pytest.raises(ValueError):
        Truck("MAN", 90, "20")
