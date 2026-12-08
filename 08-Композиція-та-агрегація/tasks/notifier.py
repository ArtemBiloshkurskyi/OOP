import smtplib
from abc import ABC, abstractmethod
from email.message import EmailMessage

SMTP_PORT = 25


def _ensure_text(value, name):
    """Перевіряє, що значення є непорожнім рядком."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} не може бути порожнім")


class Transport(ABC):
    """Інтерфейс транспорту; Notifier агрегує його (залежність ззовні)."""

    @abstractmethod
    def send(self, to, text):
        """Надсилає текст адресату."""


class SmtpTransport(Transport):
    """Транспорт через SMTP-сервер; його передають у Notifier (агрегація)."""

    def __init__(self, host, sender, port=SMTP_PORT):
        """Створює транспорт для сервера host від імені sender."""
        _ensure_text(host, "Сервер")
        _ensure_text(sender, "Відправник")
        self._host = host
        self._sender = sender
        self._port = port

    def send(self, to, text):
        """Формує лист і відправляє його через SMTP."""
        message = EmailMessage()
        message["From"] = self._sender
        message["To"] = to
        message.set_content(text)
        with smtplib.SMTP(self._host, self._port) as server:
            server.send_message(message)


class FakeTransport(Transport):
    """Тестовий транспорт (агрегація в Notifier): зберігає повідомлення."""

    def __init__(self):
        """Створює порожній транспорт."""
        self._messages = []

    @property
    def messages(self):
        """Повертає кортеж пар (адресат, текст) лише для читання."""
        return tuple(self._messages)

    def send(self, to, text):
        """Запам'ятовує повідомлення."""
        self._messages.append((to, text))


class Notifier:
    """Агрегація (впровадження залежності): транспорт передають ззовні."""

    def __init__(self, transport):
        """Створює сповіщувач із будь-яким транспортом."""
        if not isinstance(transport, Transport):
            raise TypeError("Очікується об'єкт Transport")
        self._transport = transport

    def notify(self, to, text):
        """Надсилає сповіщення через переданий транспорт."""
        _ensure_text(to, "Адресат")
        _ensure_text(text, "Текст")
        self._transport.send(to, text)
