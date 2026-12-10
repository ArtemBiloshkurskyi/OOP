import pytest

from adapters import (Logger, LoggerAdapter, SensorAdapter,
                      TemperatureSensor, report_temperature)
from legacy import LegacySensor, OldLogger


@pytest.mark.parametrize("fahrenheit, celsius", [(32, 0), (212, 100),
                                                 (-40, -40)])
def test_sensor_adapter_converts(fahrenheit, celsius):
    sensor = SensorAdapter(LegacySensor(fahrenheit))
    assert sensor.celsius() == pytest.approx(celsius)
    assert isinstance(sensor, TemperatureSensor)


def test_logger_adapter_writes_line():
    old = OldLogger()
    logger = LoggerAdapter(old)
    logger.log("привіт")
    assert old.lines() == ("[INFO] привіт",)
    assert isinstance(logger, Logger)


def test_client_works_with_adapted_legacy_classes():
    old = OldLogger()
    report_temperature(SensorAdapter(LegacySensor(212)), LoggerAdapter(old))
    assert old.lines() == ("[INFO] Температура: 100.0 C",)


def test_client_works_with_fakes_too():
    class FakeSensor(TemperatureSensor):
        def celsius(self):
            return 21.5

    class FakeLogger(Logger):
        def __init__(self):
            self.messages = []

        def log(self, msg):
            self.messages.append(msg)

    logger = FakeLogger()
    report_temperature(FakeSensor(), logger)
    assert logger.messages == ["Температура: 21.5 C"]
