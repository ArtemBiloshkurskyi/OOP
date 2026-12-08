import pytest

from storage import CountingStorage, MemoryStorage, Storage


def test_memory_storage_save_load_delete_keys():
    storage = MemoryStorage()
    storage.save("a", 1)
    storage.save("b", 2)
    assert storage.load("a") == 1
    assert storage.keys() == ["a", "b"]
    storage.delete("a")
    assert storage.keys() == ["b"]


def test_save_overwrites_existing_key():
    storage = MemoryStorage()
    storage.save("a", 1)
    storage.save("a", 2)
    assert storage.load("a") == 2
    assert storage.keys() == ["a"]


def test_missing_key_raises_key_error():
    storage = MemoryStorage()
    with pytest.raises(KeyError):
        storage.load("x")
    with pytest.raises(KeyError):
        storage.delete("x")


def test_empty_storage_has_no_keys():
    assert MemoryStorage().keys() == []


def test_counting_storage_counts_every_operation():
    storage = CountingStorage(MemoryStorage())
    storage.save("a", 1)
    storage.load("a")
    storage.keys()
    storage.delete("a")
    assert storage.operations == 4


def test_counting_storage_behaves_like_wrapped_storage():
    storage = CountingStorage(MemoryStorage())
    storage.save("a", 1)
    assert storage.load("a") == 1
    with pytest.raises(KeyError):
        storage.load("x")
    assert storage.operations == 3


def test_abstract_storage_cannot_be_created():
    with pytest.raises(TypeError):
        Storage()


def test_implementations_are_storages():
    assert isinstance(MemoryStorage(), Storage)
    assert isinstance(CountingStorage(MemoryStorage()), Storage)


@pytest.mark.parametrize("key", ["", None, 5])
def test_invalid_key_raises_error(key):
    with pytest.raises(ValueError):
        MemoryStorage().save(key, 1)


def test_counting_storage_rejects_non_storage():
    with pytest.raises(TypeError):
        CountingStorage({})
