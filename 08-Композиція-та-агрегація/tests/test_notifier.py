from unittest.mock import patch

import pytest

from notifier import FakeTransport, Notifier, SmtpTransport, Transport


def test_notification_reaches_fake_transport():
    transport = FakeTransport()
    Notifier(transport).notify("ivan@example.com", "Привіт")
    assert transport.messages == (("ivan@example.com", "Привіт"),)


def test_messages_are_kept_in_order():
    transport = FakeTransport()
    notifier = Notifier(transport)
    notifier.notify("a", "1")
    notifier.notify("b", "2")
    assert transport.messages == (("a", "1"), ("b", "2"))


def test_empty_fake_transport_has_no_messages():
    assert FakeTransport().messages == ()


def test_notifier_works_with_any_transport():
    class ListTransport(Transport):
        def __init__(self):
            self.sent = []

        def send(self, to, text):
            self.sent.append(f"{to}: {text}")

    transport = ListTransport()
    Notifier(transport).notify("a", "hi")
    assert transport.sent == ["a: hi"]


def test_smtp_transport_sends_message_through_smtp():
    with patch("smtplib.SMTP") as smtp_class:
        transport = SmtpTransport("mail.example.com", "me@example.com")
        transport.send("you@example.com", "Привіт")
    smtp_class.assert_called_once_with("mail.example.com", 25)
    server = smtp_class.return_value.__enter__.return_value
    message = server.send_message.call_args[0][0]
    assert message["To"] == "you@example.com"
    assert message["From"] == "me@example.com"
    assert message.get_content().strip() == "Привіт"


def test_abstract_transport_cannot_be_created():
    with pytest.raises(TypeError):
        Transport()


def test_notifier_rejects_non_transport():
    with pytest.raises(TypeError):
        Notifier("smtp")


@pytest.mark.parametrize("to, text", [("", "hi"), ("  ", "hi"), (None, "hi"),
                                      ("a", ""), ("a", None)])
def test_invalid_notification_raises_error(to, text):
    transport = FakeTransport()
    with pytest.raises(ValueError):
        Notifier(transport).notify(to, text)
    assert transport.messages == ()


def test_invalid_smtp_settings_raise_error():
    with pytest.raises(ValueError):
        SmtpTransport("", "me@example.com")
    with pytest.raises(ValueError):
        SmtpTransport("mail.example.com", "")
