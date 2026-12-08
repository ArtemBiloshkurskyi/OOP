import pytest

from transaction import Database, Transaction


def test_changes_are_kept_when_no_error():
    db = Database({"a": 1})
    with Transaction(db) as tx:
        tx.set("b", 2)
        tx.set("a", 10)
    assert db.data == {"a": 10, "b": 2}


def test_changes_are_rolled_back_and_exception_is_not_swallowed():
    db = Database({"a": 1, "b": 2})
    with pytest.raises(RuntimeError):
        with Transaction(db) as tx:
            tx.set("a", 100)
            tx.delete("b")
            tx.set("c", 3)
            raise RuntimeError("збій")
    assert db.data == {"a": 1, "b": 2}


def test_rollback_restores_nested_mutable_values():
    db = Database({"items": [1, 2]})
    with pytest.raises(ValueError):
        with Transaction(db) as tx:
            tx.get("items").append(3)
            raise ValueError("збій")
    assert db.data == {"items": [1, 2]}


def test_rollback_of_empty_database():
    db = Database()
    with pytest.raises(RuntimeError):
        with Transaction(db) as tx:
            tx.set("a", 1)
            raise RuntimeError("збій")
    assert db.data == {}


def test_exit_returns_false_so_exception_propagates():
    transaction = Transaction(Database())
    transaction.__enter__()
    assert transaction.__exit__(ValueError, ValueError("x"), None) is False


def test_data_property_returns_copy():
    db = Database({"a": [1]})
    db.data["a"].append(2)
    db.data["b"] = 5
    assert db.data == {"a": [1]}


def test_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        Database().get("x")
    with pytest.raises(KeyError):
        Database().delete("x")


def test_invalid_arguments_raise_errors():
    with pytest.raises(TypeError):
        Transaction({})
    with pytest.raises(ValueError):
        Database([1])
    with pytest.raises(ValueError):
        Database().set("", 1)
