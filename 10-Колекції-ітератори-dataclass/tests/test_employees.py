import pytest

from employees import (Employee, dept_totals, group_by, sort_employees,
                       top_n)


def make_staff():
    return [Employee("Олена", "IT", 3000), Employee("Іван", "HR", 2000),
            Employee("Марія", "IT", 5000), Employee("Петро", "HR", 2500)]


def test_sort_by_dept_then_salary_descending():
    names = [e.name for e in sort_employees(make_staff())]
    assert names == ["Петро", "Іван", "Марія", "Олена"]


def test_group_by_dept_and_by_custom_key():
    groups = group_by(make_staff(), lambda e: e.dept)
    assert sorted(groups) == ["HR", "IT"]
    assert [e.name for e in groups["IT"]] == ["Олена", "Марія"]
    rich = group_by(make_staff(), lambda e: e.salary >= 3000)
    assert len(rich[True]) == 2 and len(rich[False]) == 2


def test_top_n_returns_highest_salaries():
    assert [e.name for e in top_n(make_staff(), 2)] == ["Марія", "Олена"]
    assert len(top_n(make_staff(), 10)) == 4


def test_dept_totals():
    assert dept_totals(make_staff()) == {"IT": 8000, "HR": 4500}


def test_empty_boundaries():
    assert sort_employees([]) == []
    assert group_by([], lambda e: e.dept) == {}
    assert top_n(make_staff(), 0) == []
    assert dept_totals([]) == {}


def test_employee_is_immutable_dataclass():
    employee = Employee("Олена", "IT", 3000)
    with pytest.raises(AttributeError):
        employee.salary = 1
    assert employee == Employee("Олена", "IT", 3000)


@pytest.mark.parametrize("name, dept, salary", [("", "IT", 1), ("а", "", 1),
                                                ("а", "IT", -1),
                                                ("а", "IT", "1")])
def test_invalid_employee_raises_error(name, dept, salary):
    with pytest.raises(ValueError):
        Employee(name, dept, salary)


def test_invalid_arguments_raise_error():
    with pytest.raises(ValueError):
        top_n(make_staff(), -1)
    with pytest.raises(ValueError):
        group_by(make_staff(), "dept")
