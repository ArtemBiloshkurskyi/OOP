from pricing import PercentDiscount

EMPLOYEE_PERCENT_OFF = 30


class EmployeeDiscount(PercentDiscount):
    """Працівник: додано без змін наявних класів."""

    PERCENT_OFF = EMPLOYEE_PERCENT_OFF
