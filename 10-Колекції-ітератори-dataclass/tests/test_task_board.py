import pytest

from task_board import Priority, Status, Task, by_status, next_task


def test_enums_have_expected_members():
    assert [s.value for s in Status] == ["todo", "doing", "done"]
    assert Status("doing") is Status.DOING
    assert Priority.HIGH > Priority.LOW
    assert Priority.MEDIUM == 2


def test_advance_moves_through_all_states():
    task = Task("Написати код", Priority.HIGH)
    assert task.status is Status.TODO
    assert task.advance() is Status.DOING
    assert task.advance() is Status.DONE


def test_advance_of_finished_task_raises_error():
    task = Task("Готове", Priority.LOW, Status.DONE)
    with pytest.raises(ValueError):
        task.advance()
    assert task.status is Status.DONE


def test_by_status_filters_tasks():
    tasks = [Task("а", Priority.LOW), Task("б", Priority.LOW, Status.DONE),
             Task("в", Priority.HIGH)]
    assert [t.title for t in by_status(tasks, Status.TODO)] == ["а", "в"]
    assert by_status(tasks, Status.DOING) == []


def test_next_task_is_highest_priority_among_unfinished():
    tasks = [Task("а", Priority.LOW), Task("б", Priority.HIGH, Status.DONE),
             Task("в", Priority.MEDIUM, Status.DOING),
             Task("г", Priority.MEDIUM)]
    assert next_task(tasks).title == "в"


def test_next_task_boundaries():
    assert next_task([]) is None
    assert next_task([Task("а", Priority.HIGH, Status.DONE)]) is None


def test_dataclass_equality_and_defaults():
    assert Task("а", Priority.LOW) == Task("а", Priority.LOW, Status.TODO)
    assert Task("а", Priority.LOW) != Task("а", Priority.HIGH)


@pytest.mark.parametrize("title, priority, status", [
    ("", Priority.LOW, Status.TODO), ("а", 2, Status.TODO),
    ("а", Priority.LOW, "todo"), (None, Priority.LOW, Status.TODO)])
def test_invalid_task_raises_error(title, priority, status):
    with pytest.raises(ValueError):
        Task(title, priority, status)
