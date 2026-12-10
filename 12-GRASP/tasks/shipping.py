LOCAL_CITY = "Київ"
LOCAL_COST = 50
REGIONAL_COST = 100


def _ensure_name(value, what):
    """Перевіряє, що значення є непорожнім рядком."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} не може бути порожнім")
    return value.strip()


class City:
    """Місто: знає лише свою назву."""

    def __init__(self, name):
        """Створює місто."""
        self._name = _ensure_name(name, "Назва міста")

    @property
    def name(self):
        """Повертає назву міста (кінець ланцюжка делегування)."""
        return self._name


class Address:
    """GRASP Low Coupling: адреса делегує назву міста, ховаючи City."""

    def __init__(self, street, city):
        """Створює адресу; місто має бути об'єктом City."""
        if not isinstance(city, City):
            raise TypeError("Очікується об'єкт City")
        self._street = _ensure_name(street, "Вулиця")
        self._city = city

    def city_name(self):
        """Повертає назву міста."""
        return self._city.name


class Customer:
    """GRASP Low Coupling: клієнт делегує city_name(), ховаючи Address."""

    def __init__(self, name, address):
        """Створює клієнта з адресою."""
        if not isinstance(address, Address):
            raise TypeError("Очікується об'єкт Address")
        self._name = _ensure_name(name, "Ім'я")
        self._address = address

    def city_name(self):
        """Повертає назву міста клієнта через адресу."""
        return self._address.city_name()


class Shipping:
    """GRASP Low Coupling: працює з будь-чим, що має city_name()."""

    def cost(self, customer):
        """Повертає вартість доставки за назвою міста."""
        if customer.city_name() == LOCAL_CITY:
            return LOCAL_COST
        return REGIONAL_COST
