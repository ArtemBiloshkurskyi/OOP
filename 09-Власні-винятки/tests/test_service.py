import pytest

from service import (AppError, BatchError, NotFoundError, Repository,
                     UserNotFoundError, UserService, process_all)


def make_service():
    return UserService(Repository({1: "Олена", 2: "Іван"}))


def test_service_returns_existing_user():
    assert make_service().get_user(2) == "Іван"


def test_missing_user_is_translated_with_chained_cause():
    with pytest.raises(UserNotFoundError) as info:
        make_service().get_user(99)
    assert info.value.user_id == 99
    assert isinstance(info.value.__cause__, NotFoundError)
    assert info.value.__cause__.entity_id == 99


def test_repository_raises_not_found_error_with_id():
    with pytest.raises(NotFoundError) as info:
        Repository({}).get("x")
    assert info.value.entity_id == "x"


def test_all_errors_share_one_base_class():
    for error_class in (NotFoundError, UserNotFoundError, BatchError):
        assert issubclass(error_class, AppError)
    with pytest.raises(AppError):
        make_service().get_user(99)


def test_process_all_returns_results_when_no_errors():
    assert process_all([1, 2, 3], lambda x: x * 2) == [2, 4, 6]
    assert process_all([], lambda x: x) == []


def test_process_all_handles_every_item_and_collects_errors():
    handled = []

    def fn(item):
        handled.append(item)
        if item % 2 == 0:
            raise ValueError(f"парне {item}")
        return item

    with pytest.raises(BatchError) as info:
        process_all([1, 2, 3, 4, 5], fn)
    assert handled == [1, 2, 3, 4, 5]
    assert [str(e) for e in info.value.errors] == ["парне 2", "парне 4"]


def test_batch_error_works_with_service_errors():
    service = make_service()
    with pytest.raises(BatchError) as info:
        process_all([1, 98, 99], service.get_user)
    assert [e.user_id for e in info.value.errors] == [98, 99]


def test_invalid_repository_raises_value_error():
    with pytest.raises(ValueError):
        Repository([1, 2])
