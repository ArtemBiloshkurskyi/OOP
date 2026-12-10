import pytest

from payroll import Employee, Payroll, PercentRule, default_rules
from payroll_io import PayslipFormatter, SalaryRepository, SqlSalaryRepository


class FakeRepository(SalaryRepository):
    def __init__(self):
        self.saved = []

    def save(self, name, salary):
        self.saved.append((name, salary))


class FakeConnection:
    def __init__(self):
        self.calls = []

    def execute(self, sql, params):
        self.calls.append(params)


def legacy_salary(position, base):
    """Старий ланцюжок if position == ...; еталон поведінки."""
    if position == "developer":
        return base * 1.1
    if position == "manager":
        return base * 1.5
    if position == "intern":
        return base * 0.5
    raise ValueError("Невідома посада")


def make_payroll(repository):
    return Payroll(default_rules(), repository, PayslipFormatter())


@pytest.mark.parametrize("position", ["developer", "manager", "intern"])
def test_behavior_is_preserved(position):
    repository = FakeRepository()
    employee = Employee("Оля", position, 1000)
    make_payroll(repository).run(employee)
    assert repository.saved[0][1] == pytest.approx(
        legacy_salary(position, 1000))


def test_payslip_text():
    text = make_payroll(FakeRepository()).run(Employee("Оля", "intern", 100))
    assert text == "Розрахунковий лист: Оля (intern) - 50.0"


def test_new_position_added_without_changes():
    rules = default_rules()
    rules["director"] = PercentRule(300)
    repository = FakeRepository()
    Payroll(rules, repository, PayslipFormatter()).run(
        Employee("Іван", "director", 100))
    assert repository.saved == [("Іван", 300)]


def test_unknown_position_saves_nothing():
    repository = FakeRepository()
    with pytest.raises(ValueError):
        make_payroll(repository).run(Employee("Оля", "cook", 100))
    assert repository.saved == []


def test_sql_repository_uses_connection():
    connection = FakeConnection()
    SqlSalaryRepository(connection).save("Оля", 10)
    assert connection.calls == [("Оля", 10)]
