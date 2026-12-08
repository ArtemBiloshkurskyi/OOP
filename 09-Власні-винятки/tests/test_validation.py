import pytest

from validation import ValidationError, collect_errors, validate_user

VALID = {"name": "Олена", "age": 30, "email": "o@example.com"}


def make_data(**changes):
    data = dict(VALID)
    data.update(changes)
    return data


def test_valid_user_passes():
    assert validate_user(VALID) is None
    assert collect_errors(VALID) == []


@pytest.mark.parametrize("field, value", [
    ("name", ""), ("name", "   "), ("name", None),
    ("age", -1), ("age", 151), ("age", "30"), ("age", None),
    ("email", "olena.example.com"), ("email", None)])
def test_invalid_field_raises_error_with_field_name(field, value):
    with pytest.raises(ValidationError) as info:
        validate_user(make_data(**{field: value}))
    assert info.value.field == field
    assert info.value.message


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_are_valid(age):
    assert validate_user(make_data(age=age)) is None


def test_validate_user_reports_first_problem_only():
    data = make_data(name="", age=-5, email="x")
    with pytest.raises(ValidationError) as info:
        validate_user(data)
    assert info.value.field == "name"


def test_collect_errors_returns_all_problems():
    errors = collect_errors({"name": "", "age": 200, "email": "x"})
    assert [e.field for e in errors] == ["name", "age", "email"]
    assert all(isinstance(e, ValidationError) for e in errors)


def test_missing_fields_are_errors():
    assert [e.field for e in collect_errors({})] == ["name", "age", "email"]


def test_validation_error_is_a_value_error():
    assert issubclass(ValidationError, ValueError)


@pytest.mark.parametrize("data", [None, [], "user"])
def test_non_dict_data_raises_type_error(data):
    with pytest.raises(TypeError):
        validate_user(data)
