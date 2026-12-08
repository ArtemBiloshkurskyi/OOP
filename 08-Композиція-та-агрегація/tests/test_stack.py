import pytest

from stack import Stack


def test_push_pop_peek_and_size():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.size() == 2
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.size() == 0


def test_pop_and_peek_on_empty_stack_raise_error():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_stack_does_not_inherit_from_list():
    assert not isinstance(Stack(), list)
    assert Stack.__bases__ == (object,)


@pytest.mark.parametrize("name", ["append", "insert", "sort", "extend",
                                  "remove", "reverse", "clear", "__getitem__"])
def test_list_methods_are_not_available(name):
    assert not hasattr(Stack(), name)


def test_internal_list_is_not_exposed():
    stack = Stack()
    stack.push(1)
    public = [n for n in dir(stack) if not n.startswith("_")]
    assert public == ["peek", "pop", "push", "size"]


def test_stacks_are_independent():
    first, second = Stack(), Stack()
    first.push(1)
    assert second.size() == 0
