from cinema import Booking


class BookingRepository:
    """GRASP Pure Fabrication: штучний клас лише для зберігання."""

    def __init__(self):
        """Створює порожній репозиторій."""
        self._bookings = {}

    def add(self, booking):
        """Зберігає бронювання; зайняте місце кидає ValueError."""
        if not isinstance(booking, Booking):
            raise TypeError("Очікується об'єкт Booking")
        if booking.seat in self._bookings:
            raise ValueError(f"Місце {booking.seat} уже зайняте")
        self._bookings[booking.seat] = booking

    def count(self):
        """Повертає кількість бронювань."""
        return len(self._bookings)


class BookingController:
    """GRASP Controller: приймає запит UI й перетворює помилки у відповідь."""

    def __init__(self, session, repository):
        """Створює контролер для сеансу й репозиторію."""
        self._session = session
        self._repository = repository

    def book(self, seat, rule):
        """Бронює місце; повертає словник з ok, price або error."""
        try:
            booking = self._session.book(seat, rule)
            self._repository.add(booking)
        except ValueError as error:
            return {"ok": False, "error": str(error)}
        return {"ok": True, "seat": booking.seat, "price": booking.price}
