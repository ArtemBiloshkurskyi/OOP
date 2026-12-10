# Кіно: сеанс, цінові правила й бронювання (завдання 12.10).
#
# Таблиця відповідальностей:
# відповідальність          -> клас             -> принцип GRASP
# знати місця й базову ціну -> Session          -> Information Expert
# створити бронювання       -> Session          -> Creator
# рахувати ціну за типом    -> PriceRule        -> Polymorphism
# звичайна / VIP ціна       -> Standard, Vip    -> Polymorphism
# зберігати бронювання      -> BookingRepository-> Pure Fabrication
# приймати запити від UI    -> BookingController-> Controller
# не знати про зберігання   -> Session          -> Low Coupling
from numbers import Real

PERCENT = 100
VIP_PERCENT = 150


class PriceRule:
    """GRASP Polymorphism: кожне правило саме рахує ціну місця."""

    def apply(self, base_price):
        """Повертає ціну місця для базової ціни сеансу."""
        raise NotImplementedError


class Standard(PriceRule):
    """Звичайне місце: базова ціна."""

    def apply(self, base_price):
        """Повертає базову ціну без змін."""
        return base_price


class Vip(PriceRule):
    """VIP-місце: ціна в півтора раза вища."""

    def apply(self, base_price):
        """Повертає базову ціну, збільшену до VIP_PERCENT відсотків."""
        return base_price * VIP_PERCENT / PERCENT


class Booking:
    """Бронювання: незмінний запис про місце й сплачену ціну."""

    def __init__(self, seat, price):
        """Створює бронювання місця за ціною."""
        self._seat = seat
        self._price = price

    @property
    def seat(self):
        """Повертає номер місця (ключ для репозиторію)."""
        return self._seat

    @property
    def price(self):
        """Повертає ціну бронювання (потрібна відповіді контролера)."""
        return self._price


class Session:
    """GRASP Information Expert і Creator: знає місця, створює Booking."""

    def __init__(self, seats, base_price):
        """Створює сеанс із місцями 1..seats і базовою ціною."""
        if not isinstance(seats, int) or seats <= 0:
            raise ValueError("Кількість місць має бути додатним цілим")
        if not isinstance(base_price, Real) or base_price < 0:
            raise ValueError("Ціна має бути числом >= 0")
        self._seats = seats
        self._base_price = base_price

    def book(self, seat, rule):
        """Створює бронювання; неіснуюче місце кидає ValueError."""
        if not isinstance(seat, int) or not 1 <= seat <= self._seats:
            raise ValueError(f"Місця {seat} не існує")
        return Booking(seat, rule.apply(self._base_price))
