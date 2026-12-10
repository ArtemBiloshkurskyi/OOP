import pytest

from observers import AlertObserver, PriceLogger
from stock import Observer, Stock


def test_logger_records_history():
    stock, logger = Stock("AAPL", 100), PriceLogger()
    stock.attach(logger)
    stock.set_price(101)
    stock.set_price(99)
    assert logger.history() == (("AAPL", 101), ("AAPL", 99))


def test_alert_only_above_threshold():
    stock, alert = Stock("AAPL", 100), AlertObserver(150)
    stock.attach(alert)
    stock.set_price(150)
    assert alert.alerts() == ()
    stock.set_price(151)
    assert alert.alerts() == ("AAPL: 151 перевищує 150",)


def test_detach_stops_notifications():
    stock, logger = Stock("AAPL", 100), PriceLogger()
    stock.attach(logger)
    stock.detach(logger)
    stock.set_price(120)
    assert logger.history() == ()


def test_several_observers_get_the_same_event():
    stock = Stock("AAPL", 100)
    logger, alert = PriceLogger(), AlertObserver(50)
    stock.attach(logger)
    stock.attach(alert)
    stock.set_price(60)
    assert len(logger.history()) == 1
    assert len(alert.alerts()) == 1


def test_new_observer_without_changing_stock():
    class Counter(Observer):
        def __init__(self):
            self.count = 0

        def update(self, symbol, price):
            self.count += 1

    stock, counter = Stock("AAPL", 1), Counter()
    stock.attach(counter)
    stock.set_price(2)
    assert counter.count == 1


def test_attach_detach_errors():
    stock, logger = Stock("AAPL", 1), PriceLogger()
    with pytest.raises(ValueError):
        stock.detach(logger)
    stock.attach(logger)
    with pytest.raises(ValueError):
        stock.attach(logger)


@pytest.mark.parametrize("symbol, price", [("", 1), ("A", -1), ("A", "1")])
def test_invalid_stock(symbol, price):
    with pytest.raises(ValueError):
        Stock(symbol, price)


def test_price_property():
    stock = Stock("AAPL", 10)
    stock.set_price(0)
    assert stock.price == 0
