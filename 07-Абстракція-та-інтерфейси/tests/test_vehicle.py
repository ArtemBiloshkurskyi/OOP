import pytest

from vehicle import Bicycle, Car, Plane, Vehicle


def test_max_speed_of_each_vehicle():
    assert Car().max_speed == 180
    assert Bicycle().max_speed == 25
    assert Plane().max_speed == 900


def test_travel_time_uses_max_speed():
    assert Car().travel_time(180) == 1
    assert Bicycle().travel_time(50) == 2
    assert Plane().travel_time(450) == 0.5


def test_zero_distance_takes_no_time():
    for vehicle in (Car(), Bicycle(), Plane()):
        assert vehicle.travel_time(0) == 0


def test_abstract_vehicle_cannot_be_created():
    with pytest.raises(TypeError):
        Vehicle()


def test_subclass_without_max_speed_cannot_be_created():
    class Broken(Vehicle):
        pass

    with pytest.raises(TypeError):
        Broken()


def test_implementations_are_vehicles():
    for vehicle in (Car(), Bicycle(), Plane()):
        assert isinstance(vehicle, Vehicle)


@pytest.mark.parametrize("km", [-1, "100", None])
def test_invalid_distance_raises_error(km):
    with pytest.raises(ValueError):
        Car().travel_time(km)
