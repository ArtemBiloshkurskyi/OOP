from dataclasses import asdict, replace

import pytest

from point import Point, Student


def test_dataclass_generates_eq_and_repr():
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) != Point(2, 1)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Student("Олена")) == (
        "Student(name='Олена', group='КН-21', grades=[])")


def test_points_are_sortable_because_of_order_true():
    points = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(points) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert Point(1, 2) < Point(1, 3)
    assert Point(2, 0) >= Point(1, 9)


def test_asdict_and_replace():
    point = Point(1, 2)
    assert asdict(point) == {"x": 1, "y": 2}
    moved = replace(point, x=10)
    assert moved == Point(10, 2)
    assert point == Point(1, 2)
    student = Student("Олена", grades=[90, 80])
    assert asdict(student) == {"name": "Олена", "group": "КН-21",
                               "grades": [90, 80]}


def test_student_defaults_and_custom_group():
    student = Student("Олена")
    assert student.group == "КН-21"
    assert student.grades == []
    assert Student("Іван", "КН-22").group == "КН-22"


def test_students_do_not_share_grades():
    first, second = Student("А"), Student("Б")
    first.grades.append(100)
    assert second.grades == []


def test_student_copies_the_passed_list():
    source = [90]
    student = Student("Олена", grades=source)
    source.append(50)
    assert student.grades == [90]


@pytest.mark.parametrize("x, y", [("1", 2), (1, None), ([], 0)])
def test_invalid_point_raises_error(x, y):
    with pytest.raises(ValueError):
        Point(x, y)


@pytest.mark.parametrize("name", ["", "   ", None, 5])
def test_invalid_student_name_raises_error(name):
    with pytest.raises(ValueError):
        Student(name)
