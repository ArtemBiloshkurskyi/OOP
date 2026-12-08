import pytest

from notifier import (EmailNotifier, Notifier, PushNotifier, SmsNotifier,
                      broadcast)


def test_each_channel_formats_its_message():
    assert EmailNotifier().send("ivan", "Привіт") == "[Email] ivan: Привіт"
    assert SmsNotifier().send("ivan", "Привіт") == "[SMS] ivan: Привіт"
    assert PushNotifier().send("ivan", "Привіт") == "[Push] ivan: Привіт"


def test_sms_truncates_text_to_20_characters():
    assert SmsNotifier().send("a", "x" * 21) == "[SMS] a: " + "x" * 20
    assert SmsNotifier().send("a", "x" * 20) == "[SMS] a: " + "x" * 20
    assert SmsNotifier().send("a", "") == "[SMS] a: "


def test_broadcast_returns_all_messages_in_order():
    notifiers = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    assert broadcast(notifiers, "a", "hi") == [
        "[Email] a: hi", "[SMS] a: hi", "[Push] a: hi"]


def test_broadcast_without_notifiers_is_empty():
    assert broadcast([], "a", "hi") == []


def test_all_channels_are_notifiers():
    for channel in (EmailNotifier(), SmsNotifier(), PushNotifier()):
        assert isinstance(channel, Notifier)


def test_base_notifier_cannot_deliver():
    with pytest.raises(NotImplementedError):
        Notifier().send("a", "hi")


@pytest.mark.parametrize("to", ["", "   ", None, 5])
def test_invalid_recipient_raises_error(to):
    with pytest.raises(ValueError):
        EmailNotifier().send(to, "hi")


@pytest.mark.parametrize("text", [None, 5, ["hi"]])
def test_invalid_text_raises_error(text):
    with pytest.raises(ValueError):
        SmsNotifier().send("a", text)
