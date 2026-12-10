import pytest

from commands import Command, DeleteCommand, InsertCommand
from editor import TextEditor
from history import History


def test_insert_and_undo():
    editor = TextEditor("Hello")
    history = History(editor)
    history.execute(InsertCommand(5, " world"))
    assert editor.text == "Hello world"
    history.undo()
    assert editor.text == "Hello"


def test_delete_undo_redo():
    editor = TextEditor("Hello world")
    history = History(editor)
    history.execute(DeleteCommand(5, 6))
    assert editor.text == "Hello"
    history.undo()
    assert editor.text == "Hello world"
    history.redo()
    assert editor.text == "Hello"


def test_new_command_clears_redo():
    editor = TextEditor()
    history = History(editor)
    history.execute(InsertCommand(0, "a"))
    history.undo()
    history.execute(InsertCommand(0, "b"))
    with pytest.raises(ValueError):
        history.redo()
    assert editor.text == "b"


def test_empty_history_errors():
    history = History(TextEditor())
    with pytest.raises(ValueError):
        history.undo()
    with pytest.raises(ValueError):
        history.redo()


def test_many_undos_return_to_start():
    editor = TextEditor("x")
    history = History(editor)
    history.execute(InsertCommand(1, "y"))
    history.execute(InsertCommand(2, "z"))
    history.undo()
    history.undo()
    assert editor.text == "x"


@pytest.mark.parametrize("pos, length", [(-1, 1), (0, 6), (3, 3), (0, -1)])
def test_invalid_delete(pos, length):
    with pytest.raises(ValueError):
        TextEditor("hello").delete(pos, length)


def test_invalid_insert_position():
    with pytest.raises(ValueError):
        TextEditor("hi").insert(3, "x")
    with pytest.raises(ValueError):
        TextEditor("hi").insert(-1, "x")


def test_new_command_without_changing_history():
    class Upper(Command):
        def __init__(self):
            self._old = ""

        def execute(self, editor):
            self._old = editor.delete(0, len(editor.text))
            editor.insert(0, self._old.upper())

        def undo(self, editor):
            editor.delete(0, len(editor.text))
            editor.insert(0, self._old)

    editor = TextEditor("abc")
    history = History(editor)
    history.execute(Upper())
    assert editor.text == "ABC"
    history.undo()
    assert editor.text == "abc"
