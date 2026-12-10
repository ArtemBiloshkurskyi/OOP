import pytest

from order_adapters import MySqlRepository, SmtpEmailer
from order_service import Notifier, Order, OrderRepository, OrderService


class InMemoryRepository(OrderRepository):
    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


class FakeConnection:
    def __init__(self):
        self.calls = []

    def execute(self, sql, params):
        self.calls.append((sql, params))


class FakeClient:
    def __init__(self):
        self.sent = []

    def send_message(self, message):
        self.sent.append(message)


@pytest.fixture
def parts():
    return InMemoryRepository(), FakeNotifier()


def test_place_saves_and_notifies(parts):
    repository, notifier = parts
    order = Order(1, 100)
    OrderService(repository, notifier).place(order)
    assert repository.orders == [order]
    assert notifier.messages == ["Замовлення №1 прийнято"]


def test_service_works_with_any_implementation():
    repository, notifier = InMemoryRepository(), FakeNotifier()
    service = OrderService(repository, notifier)
    service.place(Order(1, 10))
    service.place(Order(2, 20))
    assert len(repository.orders) == 2
    assert len(notifier.messages) == 2


def test_invalid_order(parts):
    with pytest.raises(TypeError):
        OrderService(*parts).place("замовлення")
    assert parts[0].orders == []


def test_mysql_adapter_uses_connection():
    connection = FakeConnection()
    MySqlRepository(connection).save(Order(5, 50))
    assert connection.calls[0][1] == (5, 50)


def test_smtp_adapter_uses_client():
    client = FakeClient()
    SmtpEmailer(client).send("привіт")
    assert client.sent == ["привіт"]
