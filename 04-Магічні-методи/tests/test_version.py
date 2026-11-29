import pytest

from version import Version


def test_comparison_is_numeric_not_textual():
    assert Version("1.2.10") > Version("1.2.9")
    assert Version("1.10.0") > Version("1.9.0")
    assert Version("2.0.0") >= Version("1.99.99")
    assert Version("1.0.0") <= Version("1.0.0")


def test_equality_and_hash():
    assert Version("1.2.3") == Version("1.2.3")
    assert Version("1.2.3") != Version("1.2.4")
    assert Version("01.2.3") == Version("1.2.3")
    assert hash(Version("1.2.3")) == hash(Version("1.02.3"))
    assert len({Version("1.2.3"), Version("1.2.3")}) == 1


def test_sorted_orders_versions():
    versions = [Version("1.2.10"), Version("1.2.9"), Version("1.10.0")]
    ordered = sorted(versions)
    assert [str(version) for version in ordered] == [
        "1.2.9", "1.2.10", "1.10.0"]
    assert [str(version) for version in versions][0] == "1.2.10"


def test_str_and_repr():
    assert str(Version("1.2.10")) == "1.2.10"
    assert repr(Version("1.2.10")) == "Version('1.2.10')"


@pytest.mark.parametrize("text", [
    "1.2", "1.2.3.4", "a.b.c", "1..3", "", "-1.2.3", "1.2.x", None, 5])
def test_invalid_version_raises_error(text):
    with pytest.raises(ValueError):
        Version(text)


def test_incompatible_types_give_not_implemented():
    version = Version("1.0.0")
    assert version.__eq__("1.0.0") is NotImplemented
    assert version.__lt__("1.0.1") is NotImplemented
    assert version != "1.0.0"
    with pytest.raises(TypeError):
        version < "1.0.1"
