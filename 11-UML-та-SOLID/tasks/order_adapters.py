from order_service import Notifier, OrderRepository

INSERT_SQL = "INSERT INTO orders (number, total) VALUES (%s, %s)"


class MySqlRepository(OrderRepository):
    """Зберігає замовлення через з'єднання з MySQL."""

    def __init__(self, connection):
        """Приймає готове з'єднання."""
        self._connection = connection

    def save(self, order):
        """Виконує INSERT."""
        self._connection.execute(INSERT_SQL, (order.number, order.total))


class SmtpEmailer(Notifier):
    """Надсилає повідомлення поштовим клієнтом."""

    def __init__(self, client):
        """Приймає готовий поштовий клієнт."""
        self._client = client

    def send(self, message):
        """Надсилає лист."""
        self._client.send_message(message)
