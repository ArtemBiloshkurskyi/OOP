import pytest

from bank import (Account, AccountClosedError, BankError,
                  InsufficientFundsError)


def test_withdraw_too_much_raises_error_with_data():
    account = Account(100)
    with pytest.raises(InsufficientFundsError) as info:
        account.withdraw(150)
    assert info.value.balance == 100
    assert info.value.needed == 150


def test_closed_account_rejects_every_operation():
    account = Account(100)
    account.close()
    with pytest.raises(AccountClosedError) as deposit_info:
        account.deposit(10)
    with pytest.raises(AccountClosedError) as withdraw_info:
        account.withdraw(10)
    assert deposit_info.value.operation == "deposit"
    assert withdraw_info.value.operation == "withdraw"
    assert account.is_closed


def test_except_bank_error_catches_all_bank_errors():
    caught = []
    for action in (lambda a: a.withdraw(999), lambda a: a.close() or
                   a.deposit(1)):
        try:
            action(Account(10))
        except BankError as error:
            caught.append(error)
    assert [e.__class__ for e in caught] == [InsufficientFundsError,
                                             AccountClosedError]


def test_exceptions_share_one_base_class():
    assert issubclass(InsufficientFundsError, BankError)
    assert issubclass(AccountClosedError, BankError)
    assert issubclass(BankError, Exception)


def test_successful_operations_and_boundary():
    account = Account(100)
    account.deposit(50)
    account.withdraw(150)
    assert account.balance == 0


def test_failed_withdraw_does_not_change_balance():
    account = Account(100)
    with pytest.raises(BankError):
        account.withdraw(101)
    assert account.balance == 100


@pytest.mark.parametrize("amount", [0, -5, "10", None])
def test_invalid_amount_raises_value_error(amount):
    account = Account(100)
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)


@pytest.mark.parametrize("balance", [-1, "100", None])
def test_invalid_start_balance_raises_error(balance):
    with pytest.raises(ValueError):
        Account(balance)
