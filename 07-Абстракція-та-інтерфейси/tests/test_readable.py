import pytest

from readable import MemoryFile, ReadOnlyFile, Readable, Writable, copy


def test_copy_from_read_only_file_to_memory_file():
    source, target = ReadOnlyFile("Привіт"), MemoryFile("> ")
    assert copy(source, target) == 6
    assert target.read() == "> Привіт"
    assert source.read() == "Привіт"


def test_copy_between_memory_files():
    source, target = MemoryFile("abc"), MemoryFile()
    assert copy(source, target) == 3
    assert target.read() == "abc"


def test_copy_of_empty_file_copies_nothing():
    target = MemoryFile("x")
    assert copy(ReadOnlyFile(), target) == 0
    assert target.read() == "x"


def test_read_only_file_cannot_be_target():
    with pytest.raises(TypeError):
        copy(MemoryFile("a"), ReadOnlyFile("b"))


@pytest.mark.parametrize("bad", [None, "text", 5, [1]])
def test_copy_rejects_wrong_types(bad):
    with pytest.raises(TypeError):
        copy(bad, MemoryFile())
    with pytest.raises(TypeError):
        copy(MemoryFile("a"), bad)


def test_implementations_follow_their_interfaces():
    memory, read_only = MemoryFile(), ReadOnlyFile()
    assert isinstance(memory, Readable) and isinstance(memory, Writable)
    assert isinstance(read_only, Readable)
    assert not isinstance(read_only, Writable)


def test_abstract_interfaces_cannot_be_created():
    with pytest.raises(TypeError):
        Readable()
    with pytest.raises(TypeError):
        Writable()


def test_memory_file_write_appends_text():
    file = MemoryFile("a")
    file.write("b")
    file.write("")
    assert file.read() == "ab"


@pytest.mark.parametrize("value", [None, 5, ["a"]])
def test_non_string_content_raises_error(value):
    with pytest.raises(ValueError):
        MemoryFile(value)
    with pytest.raises(ValueError):
        ReadOnlyFile(value)
    with pytest.raises(ValueError):
        MemoryFile().write(value)
