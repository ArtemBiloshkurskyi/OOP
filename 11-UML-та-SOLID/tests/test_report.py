import pytest

from report import Report, ReportData
from report_formatters import CsvFormatter, TextFormatter
from report_savers import FileSaver, MemorySaver

VALUES = [1, 2, 3, 4]


class LegacyReport:
    """Старий клас, що робив усе разом; еталон поведінки."""

    def __init__(self, values):
        self.values = values

    def build_and_save(self, path):
        total = sum(self.values)
        avg = total / len(self.values)
        text = f"Сума: {total}\nСереднє: {avg}"
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)


def test_data_statistics():
    data = ReportData(VALUES)
    assert data.sum() == 10
    assert data.avg() == 2.5


def test_behavior_is_preserved(tmp_path):
    old_path = tmp_path / "old.txt"
    new_path = tmp_path / "new.txt"
    LegacyReport(VALUES).build_and_save(old_path)
    Report(ReportData(VALUES), TextFormatter(), FileSaver(new_path)).run()
    assert new_path.read_text(encoding="utf-8") == old_path.read_text(
        encoding="utf-8")


def test_memory_saver_replaces_file():
    saver = MemorySaver()
    Report(ReportData(VALUES), TextFormatter(), saver).run()
    assert saver.texts() == ("Сума: 10\nСереднє: 2.5",)


def test_csv_formatter_added_without_changes():
    saver = MemorySaver()
    text = Report(ReportData(VALUES), CsvFormatter(), saver).run()
    assert text == "sum,avg\n10,2.5"
    assert saver.texts() == (text,)


def test_single_value_boundary():
    data = ReportData([7])
    assert data.sum() == 7
    assert data.avg() == 7


@pytest.mark.parametrize("values", [[], ["a"], [1, None]])
def test_invalid_data(values):
    with pytest.raises(ValueError):
        ReportData(values)
