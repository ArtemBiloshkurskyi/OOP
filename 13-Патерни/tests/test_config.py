import pytest

from config import AppConfig


@pytest.fixture(autouse=True)
def clean_config():
    AppConfig().reset()
    yield
    AppConfig().reset()


def test_two_instances_are_one_object():
    assert AppConfig() is AppConfig()


def test_values_are_shared():
    AppConfig().set("mode", "debug")
    assert AppConfig().get("mode") == "debug"


def test_get_default():
    assert AppConfig().get("missing") is None
    assert AppConfig().get("missing", 42) == 42


def test_reset_clears_values():
    AppConfig().set("a", 1)
    AppConfig().reset()
    assert AppConfig().get("a") is None


def test_set_overwrites():
    AppConfig().set("a", 1)
    AppConfig().set("a", 2)
    assert AppConfig().get("a") == 2


@pytest.mark.parametrize("key", ["", "  ", 5, None])
def test_invalid_key(key):
    with pytest.raises(ValueError):
        AppConfig().set(key, 1)
