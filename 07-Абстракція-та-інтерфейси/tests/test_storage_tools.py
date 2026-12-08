import pytest

from storage import CountingStorage, MemoryStorage
from storage_tools import backup


def test_backup_copies_all_keys():
    source, target = MemoryStorage(), MemoryStorage()
    source.save("a", 1)
    source.save("b", 2)
    assert backup(source, target) == 2
    assert target.keys() == ["a", "b"]
    assert target.load("b") == 2


def test_backup_of_empty_storage_copies_nothing():
    target = MemoryStorage()
    assert backup(MemoryStorage(), target) == 0
    assert target.keys() == []


def test_backup_works_with_any_implementation():
    source = CountingStorage(MemoryStorage())
    source.save("a", 1)
    target = CountingStorage(MemoryStorage())
    assert backup(source, target) == 1
    assert source.operations == 3
    assert target.operations == 1


def test_backup_overwrites_existing_keys_in_target():
    source, target = MemoryStorage(), MemoryStorage()
    source.save("a", 2)
    target.save("a", 1)
    backup(source, target)
    assert target.load("a") == 2


@pytest.mark.parametrize("bad", [None, {}, "text"])
def test_backup_rejects_non_storage_arguments(bad):
    with pytest.raises(TypeError):
        backup(bad, MemoryStorage())
    with pytest.raises(TypeError):
        backup(MemoryStorage(), bad)
