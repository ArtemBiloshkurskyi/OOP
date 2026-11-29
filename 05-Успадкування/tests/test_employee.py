import pytest

from employee import Developer, Employee, Manager, total_payroll


def test_pay_of_each_employee():
    assert Employee("Олена", 1000).pay() == 1000
    assert Manager("Іван", 1000, 500).pay() == 1500
    assert Developer("Марія", 1000, 3).pay() == 2500


def test_total_payroll_sums_all_payments():
    staff = [Employee("А", 1000), Manager("Б", 1000, 500),
             Developer("В", 1000, 3)]
    assert total_payroll(staff) == 5000


def test_total_payroll_of_empty_list_is_zero():
    assert total_payroll([]) == 0


def test_isinstance_checks():
    manager = Manager("Іван", 1000, 500)
    assert isinstance(manager, Manager) and isinstance(manager, Employee)
    assert not isinstance(manager, Developer)


def test_subclass_uses_parent_constructor():
    developer = Developer("  Марія ", 1000, 2)
    assert (developer.name, developer.rate, developer.level) == (
        "Марія", 1000, 2)


def test_zero_rate_and_bonus_are_allowed():
    assert Manager("Іван", 0, 0).pay() == 0


def test_invalid_values_raise_error():
    with pytest.raises(ValueError):
        Employee("", 1000)
    with pytest.raises(ValueError):
        Employee("Олена", -1)
    with pytest.raises(ValueError):
        Manager("Іван", 1000, -1)
    with pytest.raises(ValueError):
        Developer("Марія", 1000, 0)
    with pytest.raises(ValueError):
        Developer("Марія", 1000, 1.5)


@pytest.mark.parametrize("staff", [None, 5, [1, 2], [Employee("А", 1), "Б"]])
def test_total_payroll_rejects_wrong_input(staff):
    with pytest.raises(ValueError):
        total_payroll(staff)
