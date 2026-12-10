from registration import ValidationError, Validator

MIN_PASSWORD_LENGTH = 8


class NameValidator(Validator):
    """Ім'я не порожнє."""

    def validate(self, user):
        """Перевіряє ім'я."""
        if not user.name.strip():
            raise ValidationError("Ім'я не може бути порожнім")


class EmailValidator(Validator):
    """Email містить @ і крапку в домені."""

    def validate(self, user):
        """Перевіряє формат email."""
        local, _, domain = user.email.partition("@")
        if not local or "." not in domain:
            raise ValidationError("Некоректний email")


class PasswordValidator(Validator):
    """Пароль має мінімальну довжину."""

    def validate(self, user):
        """Перевіряє довжину пароля."""
        if len(user.password) < MIN_PASSWORD_LENGTH:
            raise ValidationError("Пароль закороткий")


class UniqueEmailValidator(Validator):
    """Email ще не зареєстрований."""

    def __init__(self, repository):
        """Приймає абстракцію сховища."""
        self._repository = repository

    def validate(self, user):
        """Перевіряє унікальність email."""
        if self._repository.exists(user.email):
            raise ValidationError("Email уже зайнятий")
