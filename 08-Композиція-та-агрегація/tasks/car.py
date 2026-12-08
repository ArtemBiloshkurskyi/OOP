from numbers import Real


class Engine:
    """Двигун: частина композиції, створюється лише автомобілем."""

    def __init__(self, power):
        """Створює двигун; потужність має бути додатною."""
        if not isinstance(power, Real) or power <= 0:
            raise ValueError("Потужність має бути додатним числом")
        self._power = power
        self._running = False

    @property
    def power(self):
        """Повертає потужність двигуна (лише читання)."""
        return self._power

    @property
    def is_running(self):
        """Повертає True, якщо двигун запущено."""
        return self._running

    def start(self):
        """Запускає двигун."""
        self._running = True

    def stop(self):
        """Зупиняє двигун."""
        self._running = False


class Car:
    """Композиція: автомобіль сам створює двигун і керує ним."""

    def __init__(self, power):
        """Створює автомобіль із власним двигуном заданої потужності."""
        self._engine = Engine(power)
        self._mileage = 0

    @property
    def mileage(self):
        """Повертає пробіг у кілометрах (лише читання)."""
        return self._mileage

    @property
    def engine_running(self):
        """Повертає True, якщо двигун запущено."""
        return self._engine.is_running

    def start(self):
        """Делегує запуск двигуну."""
        self._engine.start()

    def stop(self):
        """Делегує зупинку двигуну."""
        self._engine.stop()

    def drive(self, km):
        """Їде km кілометрів; двигун має бути запущений."""
        if not isinstance(km, Real) or km < 0:
            raise ValueError("Відстань має бути числом >= 0")
        if not self._engine.is_running:
            raise RuntimeError("Двигун не запущено")
        self._mileage += km
