import pytest

from account import Account, CheckingAccount, SavingsAccount


def test_withdraw_reduces_balance():
    account = Account(100)
    account.withdraw(30)
    assert account.balance == 70
    account.withdraw(70)
    assert account.balance == 0


def test_account_cannot_go_below_zero():
    account = Account(100)
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.balance == 100


def test_savings_adds_interest():
    account = SavingsAccount(1000, 5)
    account.add_interest()
    assert account.balance == pytest.approx(1050)
    assert SavingsAccount(1000, 0).balance == 1000


def test_checking_allows_overdraft_up_to_limit():
    account = CheckingAccount(100, 50)
    account.withdraw(150)
    assert account.balance == -50
    with pytest.raises(ValueError):
        account.withdraw(1)


def test_checking_rejects_withdraw_over_limit():
    account = CheckingAccount(100, 50)
    with pytest.raises(ValueError):
        account.withdraw(151)
    assert account.balance == 100


def test_isinstance_checks():
    savings = SavingsAccount(100, 5)
    assert isinstance(savings, SavingsAccount)
    assert isinstance(savings, Account)
    assert not isinstance(savings, CheckingAccount)


def test_subclasses_use_parent_constructor():
    assert SavingsAccount(100, 5).balance == 100
    assert CheckingAccount(100, 50).balance == 100


@pytest.mark.parametrize("amount", [0, -5, "10", None])
def test_invalid_amount_raises_error(amount):
    for account in (Account(100), CheckingAccount(100, 50)):
        with pytest.raises(ValueError):
            account.withdraw(amount)


def test_invalid_constructor_values_raise_error():
    with pytest.raises(ValueError):
        Account(-1)
    with pytest.raises(ValueError):
        SavingsAccount(100, -1)
    with pytest.raises(ValueError):
        CheckingAccount(100, -1)


def test_balance_is_read_only():
    with pytest.raises(AttributeError):
        Account(100).balance = 5
