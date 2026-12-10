import pytest

from todo import TodoController, TodoList, run_ui


@pytest.fixture
def controller():
    return TodoController(TodoList())


def test_add_and_list(controller):
    assert controller.handle("add Купити хліб") == "Додано: Купити хліб"
    assert controller.handle("list") == "1. [ ] Купити хліб"


def test_done(controller):
    controller.handle("add Купити хліб")
    assert controller.handle("done 1") == "Виконано: Купити хліб"
    assert controller.handle("list") == "1. [x] Купити хліб"


def test_empty_list(controller):
    assert controller.handle("list") == "Список порожній"


@pytest.mark.parametrize("command", ["done 5", "done x", "done", "add"])
def test_errors_are_text(controller, command):
    assert controller.handle(command).startswith("Помилка:")


def test_unknown_command(controller):
    assert controller.handle("fly") == "Невідома команда: 'fly'"


def test_run_ui_prints_answers(controller):
    out = []
    run_ui(controller, ["add a", "list"], output=out.append)
    assert out == ["Додано: a", "1. [ ] a"]


def test_model_is_independent_of_ui():
    todo = TodoList()
    todo.add("a")
    assert todo.done(1) == "a"
    assert todo.items() == (("a", True),)
    with pytest.raises(ValueError):
        todo.done(2)
