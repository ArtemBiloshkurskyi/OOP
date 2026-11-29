import pytest

from person import Person, Student, Teacher, get_students


def test_info_extends_base_info():
    assert Person("Коваль", 40).info() == "Коваль, 40 р."
    assert Student("Бойко", 19, "КН-21").info() == (
        "Бойко, 19 р., група КН-21")
    assert Teacher("Шевчук", 45, "Інформатики").info() == (
        "Шевчук, 45 р., кафедра Інформатики")


def test_get_students_returns_only_students_in_order():
    first = Student("А", 18, "КН-21")
    second = Student("Б", 19, "КН-22")
    people = [Person("В", 30), first, Teacher("Г", 50, "Фізики"), second]
    assert get_students(people) == [first, second]


def test_get_students_without_students_is_empty():
    assert get_students([]) == []
    assert get_students([Person("А", 30), Teacher("Б", 40, "К")]) == []


def test_isinstance_checks():
    student = Student("Бойко", 19, "КН-21")
    assert isinstance(student, Student) and isinstance(student, Person)
    assert not isinstance(student, Teacher)
    assert not isinstance(Person("А", 30), Student)


def test_age_boundaries_are_allowed():
    assert Person("А", 0).age == 0
    assert Student("А", 150, "КН-21").age == 150


def test_subclass_uses_parent_constructor():
    student = Student("  Бойко ", 19, "КН-21")
    assert (student.surname, student.age, student.group) == (
        "Бойко", 19, "КН-21")


@pytest.mark.parametrize("surname, age", [("", 20), ("А", -1), ("А", 151),
                                          ("А", 20.5), (None, 20)])
def test_invalid_person_raises_error(surname, age):
    with pytest.raises(ValueError):
        Person(surname, age)
    with pytest.raises(ValueError):
        Student(surname, age, "КН-21")


def test_invalid_group_or_department_raises_error():
    with pytest.raises(ValueError):
        Student("А", 20, "")
    with pytest.raises(ValueError):
        Teacher("А", 40, "  ")


@pytest.mark.parametrize("people", [None, 5, "abc"])
def test_get_students_rejects_wrong_input(people):
    with pytest.raises(ValueError):
        get_students(people)
