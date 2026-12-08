import pytest

from repository import InMemoryRepository, Repository, Student


def make_repository():
    repository = InMemoryRepository()
    repository.add(Student(1, "Олена"))
    repository.add(Student(2, "Іван"))
    return repository


def test_add_get_and_all():
    repository = make_repository()
    assert repository.get(1).name == "Олена"
    assert [s.id for s in repository.all()] == [1, 2]


def test_remove_deletes_entity():
    repository = make_repository()
    repository.remove(1)
    assert [s.id for s in repository.all()] == [2]
    with pytest.raises(KeyError):
        repository.get(1)


def test_duplicate_id_raises_value_error():
    repository = make_repository()
    with pytest.raises(ValueError):
        repository.add(Student(1, "Інша"))
    assert len(repository.all()) == 2


def test_missing_id_raises_key_error():
    repository = make_repository()
    with pytest.raises(KeyError):
        repository.get(99)
    with pytest.raises(KeyError):
        repository.remove(99)


def test_empty_repository_and_copy_of_all():
    assert InMemoryRepository().all() == []
    repository = make_repository()
    repository.all().clear()
    assert len(repository.all()) == 2


def test_abstract_repository_cannot_be_created():
    with pytest.raises(TypeError):
        Repository()


def test_implementation_is_repository():
    assert isinstance(InMemoryRepository(), Repository)


@pytest.mark.parametrize("student_id, name", [(0, "А"), (-1, "А"),
                                              ("1", "А"), (1, ""),
                                              (1, None)])
def test_invalid_student_raises_error(student_id, name):
    with pytest.raises(ValueError):
        Student(student_id, name)


def test_repository_accepts_only_students():
    with pytest.raises(TypeError):
        InMemoryRepository().add("не студент")
