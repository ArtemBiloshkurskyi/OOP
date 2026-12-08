MIN_AGE = 0
MAX_AGE = 150
AT_SIGN = "@"


class ValidationError(ValueError):
    """Помилка перевірки даних; зберігає поле та повідомлення."""

    def __init__(self, field, message):
        """Запам'ятовує поле й опис проблеми."""
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message


def _name_error(data):
    """Повертає помилку імені або None."""
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return ValidationError("name", "ім'я не може бути порожнім")
    return None


def _age_error(data):
    """Повертає помилку віку або None."""
    age = data.get("age")
    if not isinstance(age, int) or not MIN_AGE <= age <= MAX_AGE:
        return ValidationError("age", "вік має бути цілим від 0 до 150")
    return None


def _email_error(data):
    """Повертає помилку email або None."""
    email = data.get("email")
    if not isinstance(email, str) or AT_SIGN not in email:
        return ValidationError("email", "адреса має містити @")
    return None


def collect_errors(data):
    """Повертає список усіх помилок у даних користувача."""
    if not isinstance(data, dict):
        raise TypeError("Дані мають бути словником")
    checks = (_name_error, _age_error, _email_error)
    errors = (check(data) for check in checks)
    return [error for error in errors if error is not None]


def validate_user(data):
    """Кидає ValidationError для першого проблемного поля."""
    errors = collect_errors(data)
    if errors:
        raise errors[0]
