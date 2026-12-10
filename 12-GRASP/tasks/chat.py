def _ensure_name(name):
    """Перевіряє, що ім'я є непорожнім рядком."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Ім'я не може бути порожнім")
    return name.strip()


class ChatUser:
    """Користувач: знає лише кімнату, а не інших користувачів."""

    def __init__(self, name):
        """Створює користувача поза кімнатою."""
        self._name = _ensure_name(name)
        self._room = None
        self._inbox = []

    @property
    def name(self):
        """Повертає ім'я користувача."""
        return self._name

    def say(self, text):
        """Надсилає текст через кімнату; поза кімнатою кидає RuntimeError."""
        if self._room is None:
            raise RuntimeError("Користувач не в кімнаті")
        self._room.broadcast(self, text)

    def receive(self, sender_name, text):
        """Отримує повідомлення від кімнати."""
        self._inbox.append((sender_name, text))

    def messages(self):
        """Повертає кортеж отриманих пар (відправник, текст)."""
        return tuple(self._inbox)

    def _attach(self, room):
        """Запам'ятовує кімнату; викликається лише з ChatRoom.join."""
        self._room = room

    def _detach(self):
        """Забуває кімнату; викликається лише з ChatRoom.leave."""
        self._room = None


class ChatRoom:
    """GRASP Indirection: кімната між користувачами, без прямих зв’язків."""

    def __init__(self):
        """Створює порожню кімнату."""
        self._users = []

    def join(self, user):
        """Додає користувача до кімнати."""
        if not isinstance(user, ChatUser):
            raise TypeError("Очікується об'єкт ChatUser")
        if user in self._users:
            raise ValueError("Користувач уже в кімнаті")
        self._users.append(user)
        user._attach(self)

    def leave(self, user):
        """Виводить користувача з кімнати."""
        if user not in self._users:
            raise ValueError("Користувача немає в кімнаті")
        self._users.remove(user)
        user._detach()

    def broadcast(self, sender, text):
        """Розсилає текст усім, крім відправника."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Текст не може бути порожнім")
        for user in self._users:
            if user is not sender:
                user.receive(sender.name, text)
