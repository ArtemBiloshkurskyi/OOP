import pytest

from course import Course


def test_enroll_students():
    course = Course("Python", 2)
    course.enroll("Оля")
    course.enroll("Іван")
    assert course.students() == ("Оля", "Іван")
    assert isinstance(course.students(), tuple)


def test_duplicate_raises():
    course = Course("Python", 3)
    course.enroll("Оля")
    with pytest.raises(ValueError):
        course.enroll("Оля")
    assert course.students() == ("Оля",)


def test_overflow_raises():
    course = Course("Python", 1)
    course.enroll("Оля")
    with pytest.raises(ValueError):
        course.enroll("Іван")
    assert len(course.students()) == 1


def test_empty_course():
    assert Course("Python", 5).students() == ()


@pytest.mark.parametrize("title, capacity", [("", 1), (" ", 1), ("a", 0),
                                             ("a", -2), ("a", 1.5), (1, 1)])
def test_invalid_course(title, capacity):
    with pytest.raises(ValueError):
        Course(title, capacity)
