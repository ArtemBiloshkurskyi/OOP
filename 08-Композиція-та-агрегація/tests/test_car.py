import pytest

from car import Car


def test_drive_increases_mileage_when_engine_runs():
    car = Car(100)
    car.start()
    car.drive(50)
    car.drive(25.5)
    assert car.mileage == 75.5


def test_drive_without_running_engine_raises_runtime_error():
    car = Car(100)
    with pytest.raises(RuntimeError):
        car.drive(1)
    car.start()
    car.stop()
    with pytest.raises(RuntimeError):
        car.drive(1)
    assert car.mileage == 0


def test_start_and_stop_are_delegated_to_engine():
    car = Car(100)
    assert not car.engine_running
    car.start()
    assert car.engine_running
    car.stop()
    assert not car.engine_running


def test_each_car_owns_its_own_engine():
    first, second = Car(100), Car(200)
    first.start()
    assert first.engine_running
    assert not second.engine_running


def test_zero_distance_is_allowed():
    car = Car(100)
    car.start()
    car.drive(0)
    assert car.mileage == 0


def test_outside_code_cannot_touch_internal_state():
    car = Car(100)
    assert not hasattr(car, "engine")
    with pytest.raises(AttributeError):
        car.mileage = 500
    with pytest.raises(AttributeError):
        car.engine_running = True


@pytest.mark.parametrize("km", [-1, "10", None])
def test_invalid_distance_raises_error(km):
    car = Car(100)
    car.start()
    with pytest.raises(ValueError):
        car.drive(km)


@pytest.mark.parametrize("power", [0, -5, "100", None])
def test_invalid_power_raises_error(power):
    with pytest.raises(ValueError):
        Car(power)
