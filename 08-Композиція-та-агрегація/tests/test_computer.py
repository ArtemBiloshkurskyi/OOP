import pytest

from computer import Computer

CPU_SPEC = ("Ryzen 5", "6 ядер", 5000)
RAM_SPEC = ("Kingston", "16 ГБ", 1500)
DISK_SPEC = ("Samsung", "512 ГБ SSD", 2500)


def make_computer():
    return Computer(CPU_SPEC, RAM_SPEC, DISK_SPEC)


def test_total_price_sums_all_parts():
    assert make_computer().total_price() == 9000


def test_spec_lists_every_part():
    assert make_computer().spec() == (
        "CPU: Ryzen 5, 6 ядер\nRAM: Kingston, 16 ГБ\n"
        "Disk: Samsung, 512 ГБ SSD")


def test_computer_creates_parts_itself_and_copies_specs():
    cpu_spec = ["Ryzen 5", "6 ядер", 5000]
    computer = Computer(cpu_spec, RAM_SPEC, DISK_SPEC)
    cpu_spec[2] = 1
    assert computer.total_price() == 9000


def test_computers_are_independent():
    cheap = Computer(("A", "x", 1), ("B", "y", 1), ("C", "z", 1))
    assert cheap.total_price() == 3
    assert make_computer().total_price() == 9000


def test_free_parts_are_allowed():
    free = Computer(("A", "x", 0), ("B", "y", 0), ("C", "z", 0))
    assert free.total_price() == 0


def test_parts_are_not_exposed_to_outside_code():
    public = [n for n in dir(make_computer()) if not n.startswith("_")]
    assert public == ["spec", "total_price"]


@pytest.mark.parametrize("spec", [None, ("a", "b"), ("a", "b", "c", "d"),
                                  "abc", ("", "b", 1), ("a", "b", -1),
                                  ("a", "b", "1")])
def test_invalid_spec_raises_error(spec):
    with pytest.raises(ValueError):
        Computer(spec, RAM_SPEC, DISK_SPEC)
