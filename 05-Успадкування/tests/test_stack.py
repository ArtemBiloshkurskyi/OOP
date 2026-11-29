import pytest

from stack import CountingStack, LimitedStack, Stack, StackFullError


def test_base_stack_is_last_in_first_out():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.is_empty()


def test_limited_stack_raises_error_when_full():
    stack = LimitedStack(2)
    stack.push(1)
    stack.push(2)
    with pytest.raises(StackFullError):
        stack.push(3)
    assert stack.size() == 2


def test_limited_stack_accepts_push_after_pop():
    stack = LimitedStack(1)
    stack.push(1)
    stack.pop()
    stack.push(2)
    assert stack.peek() == 2


def test_counting_stack_counts_push_calls():
    stack = CountingStack()
    stack.push("a")
    stack.push("b")
    stack.pop()
    assert stack.push_calls == 2
    assert stack.size() == 1


def test_isinstance_checks():
    limited, counting = LimitedStack(3), CountingStack()
    assert isinstance(limited, LimitedStack) and isinstance(limited, Stack)
    assert isinstance(counting, Stack)
    assert not isinstance(limited, CountingStack)
    assert issubclass(StackFullError, Exception)


def test_subclasses_use_parent_constructor():
    assert LimitedStack(3).is_empty()
    assert CountingStack().is_empty()


def test_pop_and_peek_on_empty_stack_raise_error():
    for stack in (Stack(), LimitedStack(1), CountingStack()):
        with pytest.raises(IndexError):
            stack.pop()
        with pytest.raises(IndexError):
            stack.peek()


@pytest.mark.parametrize("max_size", [0, -1, 1.5, "3", None])
def test_invalid_max_size_raises_error(max_size):
    with pytest.raises(ValueError):
        LimitedStack(max_size)
