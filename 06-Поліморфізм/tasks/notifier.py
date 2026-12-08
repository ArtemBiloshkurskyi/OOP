SMS_LIMIT = 20


class Notifier:
    """Канал сповіщень зі спільним методом send(to, text)."""

    def send(self, to, text):
        """Перевіряє дані й повертає надіслане повідомлення."""
        if not isinstance(to, str) or not to.strip():
            raise ValueError("Адресат не може бути порожнім")
        if not isinstance(text, str):
            raise ValueError("Текст має бути рядком")
        return self._deliver(to, text)

    def _deliver(self, to, text):
        """Формує повідомлення; кожен канал робить це по-своєму."""
        raise NotImplementedError("Канал має реалізувати _deliver")


class EmailNotifier(Notifier):
    """Сповіщення електронною поштою."""

    def _deliver(self, to, text):
        """Повертає листа без змін тексту."""
        return f"[Email] {to}: {text}"


class SmsNotifier(Notifier):
    """СМС: текст обрізається до 20 символів."""

    def _deliver(self, to, text):
        """Повертає СМС з обрізаним текстом."""
        return f"[SMS] {to}: {text[:SMS_LIMIT]}"


class PushNotifier(Notifier):
    """Push-сповіщення на пристрій."""

    def _deliver(self, to, text):
        """Повертає push-повідомлення."""
        return f"[Push] {to}: {text}"


def broadcast(notifiers, to, text):
    """Надсилає текст усіма каналами й повертає список повідомлень."""
    return [notifier.send(to, text) for notifier in notifiers]


def demo():
    """Показує розсилку через список різних каналів."""
    notifiers = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    text = "Ваше замовлення вже в дорозі"
    for message in broadcast(notifiers, "ivan", text):
        print(message)


if __name__ == "__main__":
    demo()
