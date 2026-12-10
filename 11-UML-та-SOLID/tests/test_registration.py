import pytest

from registration import (Notifier, RegistrationService, User,
                          UserRepository, ValidationError, Validator)
from registration_impl import (EmailValidator, NameValidator,
                               PasswordValidator, UniqueEmailValidator)


class FakeRepository(UserRepository):
    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)

    def exists(self, email):
        return any(user.email == email for user in self.users)


class FakeNotifier(Notifier):
    def __init__(self):
        self.sent = []

    def send(self, email, message):
        self.sent.append((email, message))


def make_service(extra=()):
    repository, notifier = FakeRepository(), FakeNotifier()
    validators = [NameValidator(), EmailValidator(), PasswordValidator(),
                  UniqueEmailValidator(repository), *extra]
    return RegistrationService(validators, repository, notifier), \
        repository, notifier


GOOD = User("Оля", "olya@example.com", "password1")


def test_successful_registration():
    service, repository, notifier = make_service()
    service.register(GOOD)
    assert repository.users == [GOOD]
    assert notifier.sent == [("olya@example.com", "Вітаємо, Оля!")]


@pytest.mark.parametrize("user", [
    User(" ", "a@b.com", "password1"),
    User("Оля", "no-at.com", "password1"),
    User("Оля", "a@b", "password1"),
    User("Оля", "a@b.com", "short"),
])
def test_invalid_user_is_rejected(user):
    service, repository, notifier = make_service()
    with pytest.raises(ValidationError):
        service.register(user)
    assert repository.users == []
    assert notifier.sent == []


def test_duplicate_email():
    service, _, _ = make_service()
    service.register(GOOD)
    with pytest.raises(ValidationError):
        service.register(GOOD)


def test_password_boundary_length():
    service, repository, _ = make_service()
    service.register(User("Оля", "a@b.com", "12345678"))
    assert len(repository.users) == 1


def test_new_rule_added_without_changing_service():
    class NoDigitsInName(Validator):
        def validate(self, user):
            if any(char.isdigit() for char in user.name):
                raise ValidationError("Цифри в імені")

    service, repository, _ = make_service([NoDigitsInName()])
    with pytest.raises(ValidationError):
        service.register(User("Оля1", "a@b.com", "password1"))
    assert repository.users == []
