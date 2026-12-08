import pytest

from contracts import ContractError, Stack, ensures, isqrt, requires


@pytest.mark.parametrize("n, root", [(0, 0), (1, 1), (15, 3), (16, 4),
                                     (17, 4), (10 ** 12, 10 ** 6)])
def test_isqrt_returns_integer_square_root(n, root):
    assert isqrt(n) == root


@pytest.mark.parametrize("n", [-1, 1.5, "4", None])
def test_isqrt_precondition_violation_raises_contract_error(n):
    with pytest.raises(ContractError) as info:
        isqrt(n)
    assert info.value.kind == "requires"


def test_postcondition_violation_raises_contract_error():
    @ensures(lambda result, n: result * result <= n, "r² <= n")
    def wrong_root(n):
        return n + 1

    with pytest.raises(ContractError) as info:
        wrong_root(4)
    assert info.value.kind == "ensures"
    assert info.value.message == "r² <= n"


def test_precondition_is_checked_before_the_call():
    calls = []

    @requires(lambda x: x > 0, "x > 0")
    def work(x):
        calls.append(x)

    with pytest.raises(ContractError):
        work(-1)
    assert calls == []
    work(1)
    assert calls == [1]


def test_stack_pop_requires_non_empty_stack():
    stack = Stack()
    with pytest.raises(ContractError) as info:
        stack.pop()
    assert info.value.kind == "requires"
    stack.push(1)
    assert stack.pop() == 1
    with pytest.raises(ContractError):
        stack.pop()


def test_decorators_keep_function_metadata():
    assert isqrt.__name__ == "isqrt"
    assert Stack.pop.__name__ == "pop"
    assert issubclass(ContractError, Exception)
