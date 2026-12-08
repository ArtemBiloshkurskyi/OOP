import pytest

from config import ConfigError, load_port


@pytest.mark.parametrize("raw, port", [(8080, 8080), ("8080", 8080),
                                       (1, 1), (65535, 65535)])
def test_valid_port_is_returned_as_int(raw, port):
    assert load_port({"port": raw}) == port


def test_missing_key_becomes_config_error_with_cause():
    with pytest.raises(ConfigError) as info:
        load_port({})
    assert isinstance(info.value.__cause__, KeyError)
    assert info.value.key == "port"


@pytest.mark.parametrize("raw", ["abc", "", "80.5"])
def test_non_integer_port_becomes_config_error_with_cause(raw):
    with pytest.raises(ConfigError) as info:
        load_port({"port": raw})
    assert isinstance(info.value.__cause__, ValueError)


@pytest.mark.parametrize("raw", [0, 65536, -1, "70000"])
def test_port_out_of_range_is_config_error_without_cause(raw):
    with pytest.raises(ConfigError) as info:
        load_port({"port": raw})
    assert info.value.__cause__ is None
    assert "поза діапазоном" in str(info.value)


def test_config_error_is_an_exception_with_key():
    assert issubclass(ConfigError, Exception)
    assert ConfigError("текст").key is None
