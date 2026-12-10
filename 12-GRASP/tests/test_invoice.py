import pytest

from invoice import Invoice, InvoiceRepository


def test_save_and_find():
    repo = InvoiceRepository()
    invoice = Invoice("A1", 100)
    repo.save(invoice)
    assert repo.find("A1") == invoice
    assert repo.find("B2") is None


def test_total_amount():
    repo = InvoiceRepository()
    assert repo.total_amount() == 0
    repo.save(Invoice("A1", 100))
    repo.save(Invoice("A2", 50))
    assert repo.total_amount() == 150


def test_resave_replaces():
    repo = InvoiceRepository()
    repo.save(Invoice("A1", 100))
    repo.save(Invoice("A1", 30))
    assert repo.find("A1").amount == 30
    assert repo.total_amount() == 30


@pytest.mark.parametrize("number, amount", [("", 1), (" ", 1), (5, 1),
                                            ("A", -1), ("A", "10")])
def test_invalid_invoice(number, amount):
    with pytest.raises(ValueError):
        Invoice(number, amount)


def test_repository_rejects_other_objects():
    with pytest.raises(TypeError):
        InvoiceRepository().save("рахунок")
