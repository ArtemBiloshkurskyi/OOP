import io

import pytest

from logger import ListLogger, Logger, NullLogger, OrderService, StreamLogger


def test_list_logger_stores_records():
    logger = ListLogger()
    logger.log("INFO", "a")
    logger.log("ERROR", "b")
    assert logger.records == [("INFO", "a"), ("ERROR", "b")]


def test_stream_logger_writes_to_stream():
    stream = io.StringIO()
    StreamLogger(stream).log("INFO", "текст")
    assert stream.getvalue() == "[INFO] текст\n"


def test_null_logger_does_nothing():
    assert NullLogger().log("INFO", "a") is None


def test_order_service_logs_success_in_any_logger():
    for logger in (ListLogger(), StreamLogger(io.StringIO()), NullLogger()):
        assert OrderService(logger).place("Книга", 2) == ("Книга", 2)


def test_order_service_logs_success_and_failure():
    logger = ListLogger()
    service = OrderService(logger)
    service.place("Книга", 2)
    with pytest.raises(ValueError):
        service.place("", 1)
    assert logger.records == [("INFO", "Замовлення прийнято: Книга x2"),
                              ("ERROR", "Некоректне замовлення: ''")]


@pytest.mark.parametrize("item, quantity", [("", 1), ("  ", 1), (None, 1),
                                            ("Книга", 0), ("Книга", -1),
                                            ("Книга", 1.5)])
def test_invalid_order_is_logged_and_rejected(item, quantity):
    logger = ListLogger()
    with pytest.raises(ValueError):
        OrderService(logger).place(item, quantity)
    assert logger.records[0][0] == "ERROR"


def test_records_is_a_copy():
    logger = ListLogger()
    logger.log("INFO", "a")
    logger.records.clear()
    assert len(logger.records) == 1


def test_abstract_logger_cannot_be_created():
    with pytest.raises(TypeError):
        Logger()


def test_implementations_are_loggers_and_invalid_arguments():
    for logger in (ListLogger(), NullLogger(), StreamLogger(io.StringIO())):
        assert isinstance(logger, Logger)
    with pytest.raises(ValueError):
        StreamLogger(5)
    with pytest.raises(TypeError):
        OrderService("не логер")
