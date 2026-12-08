import pytest

from team import Employee, Team


def test_employee_can_belong_to_several_teams():
    ivan = Employee("Іван", 1000)
    first, second = Team("Backend"), Team("QA")
    first.add_member(ivan)
    second.add_member(ivan)
    assert ivan.teams == (first, second)
    assert first.members == (ivan,) and second.members == (ivan,)


def test_remove_member_updates_both_sides():
    ivan = Employee("Іван", 1000)
    first, second = Team("Backend"), Team("QA")
    first.add_member(ivan)
    second.add_member(ivan)
    first.remove_member(ivan)
    assert ivan.teams == (second,)
    assert first.members == ()


def test_total_salary_sums_members():
    team = Team("Backend")
    team.add_member(Employee("А", 1000))
    team.add_member(Employee("Б", 2500.5))
    assert team.total_salary() == 3500.5


def test_empty_team_has_zero_salary():
    assert Team("Порожня").total_salary() == 0


def test_employee_lives_after_team_is_removed():
    ivan = Employee("Іван", 1000)
    team = Team("Backend")
    team.add_member(ivan)
    del team
    assert ivan.salary == 1000


def test_duplicate_member_and_unknown_member_raise_errors():
    team, ivan = Team("Backend"), Employee("Іван", 1000)
    team.add_member(ivan)
    with pytest.raises(ValueError):
        team.add_member(ivan)
    with pytest.raises(ValueError):
        team.remove_member(Employee("Інший", 1))
    assert len(team.members) == 1


def test_outside_code_cannot_change_membership_directly():
    team, ivan = Team("Backend"), Employee("Іван", 1000)
    team.add_member(ivan)
    assert isinstance(team.members, tuple)
    assert isinstance(ivan.teams, tuple)
    with pytest.raises(AttributeError):
        ivan.salary = 1


def test_team_rejects_non_employees():
    with pytest.raises(TypeError):
        Team("Backend").add_member("Іван")


@pytest.mark.parametrize("name, salary", [("", 1), ("А", -1), ("А", "100"),
                                          (None, 1)])
def test_invalid_employee_raises_error(name, salary):
    with pytest.raises(ValueError):
        Employee(name, salary)


def test_invalid_team_name_raises_error():
    with pytest.raises(ValueError):
        Team("")
