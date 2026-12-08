import pytest

from resource_manager import Resource, opened


def test_nested_resources_close_in_reverse_order():
    log = []
    with Resource("a", log):
        with Resource("b", log):
            log.append("work")
    assert log == ["open a", "open b", "work", "close b", "close a"]


def test_resources_are_closed_on_error_and_error_propagates():
    log = []
    with pytest.raises(RuntimeError):
        with Resource("a", log):
            with Resource("b", log):
                raise RuntimeError("збій")
    assert log == ["open a", "open b", "close b", "close a"]


def test_opened_behaves_like_resource():
    resource_log, function_log = [], []
    with Resource("a", resource_log), Resource("b", resource_log):
        pass
    with opened("a", function_log), opened("b", function_log):
        pass
    assert resource_log == function_log


def test_opened_closes_on_error_and_error_propagates():
    log = []
    with pytest.raises(ValueError):
        with opened("a", log):
            with opened("b", log):
                raise ValueError("збій")
    assert log == ["open a", "open b", "close b", "close a"]


def test_enter_returns_resource_and_opened_returns_name():
    with Resource("a", []) as resource:
        assert isinstance(resource, Resource)
    with opened("a", []) as name:
        assert name == "a"


def test_exit_returns_false():
    resource = Resource("a", [])
    assert resource.__exit__(None, None, None) is False


@pytest.mark.parametrize("name, log", [("", []), ("   ", []), (None, []),
                                       ("a", None), ("a", "log")])
def test_invalid_arguments_raise_value_error(name, log):
    with pytest.raises(ValueError):
        Resource(name, log)
    with pytest.raises(ValueError):
        with opened(name, log):
            pass
