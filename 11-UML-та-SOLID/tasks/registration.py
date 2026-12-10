from abc import ABC, abstractmethod
from dataclasses import dataclass


class ValidationError(Exception):
    """Користувач не пройшов перевірку правила."""


@dataclass(frozen=True)
class User:
    """Дані користувача для реєстрації."""

    name: str
    email: str
    password: str


class Validator(ABC):
    """Одне правило перевірки."""

    @abstractmethod
    def validate(self, user):
        """Кидає ValidationError, якщо правило порушено."""


class UserRepository(ABC):
    """Абстракція сховища користувачів."""

    @abstractmethod
    def save(self, user):
        """Зберігає користувача."""

    @abstractmethod
    def exists(self, email):
        """Повертає True, якщо email уже є."""


class Notifier(ABC):
    """Абстракція сповіщення."""

    @abstractmethod
    def send(self, email, message):
        """Надсилає повідомлення на адресу."""


class RegistrationService:
    """Реєструє користувача; правила, сховище й сповіщення приходять ззовні."""

    def __init__(self, validators, repository, notifier):
        """Створює сервіс із залежностями-абстракціями."""
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user):
        """Перевіряє, зберігає й сповіщає; при помилці нічого не зберігає."""
        for validator in self._validators:
            validator.validate(user)
        self._repository.save(user)
        self._notifier.send(user.email, f"Вітаємо, {user.name}!")
