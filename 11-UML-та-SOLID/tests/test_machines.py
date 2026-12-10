import pytest

from machines import MultiFunction, OldPrinter, Printer, Scanner
from machines import FaxSender, run_print_job


class FakePrinter(Printer):
    def __init__(self):
        self.jobs = []

    def print(self, document):
        self.jobs.append(document)
        return "ok"


def test_old_printer_prints():
    assert run_print_job(OldPrinter(), "doc") == "Друк: doc"


def test_old_printer_has_no_extra_methods():
    printer = OldPrinter()
    assert not isinstance(printer, Scanner)
    assert not isinstance(printer, FaxSender)
    assert not hasattr(printer, "scan")


def test_multifunction_does_everything():
    device = MultiFunction()
    assert run_print_job(device, "doc") == "Друк: doc"
    assert device.scan() == "Скан готовий"
    assert device.fax("123", "doc") == "Факс 123: doc"


def test_run_print_job_accepts_fake():
    fake = FakePrinter()
    assert run_print_job(fake, "doc") == "ok"
    assert fake.jobs == ["doc"]


def test_run_print_job_rejects_non_printer():
    with pytest.raises(TypeError):
        run_print_job(object(), "doc")


def test_interfaces_cannot_be_created():
    with pytest.raises(TypeError):
        Printer()


def test_run_print_job_with_printer_only():
    assert run_print_job(OldPrinter()) == "Друк: Тестова сторінка"
    assert run_print_job(MultiFunction()) == "Друк: Тестова сторінка"
