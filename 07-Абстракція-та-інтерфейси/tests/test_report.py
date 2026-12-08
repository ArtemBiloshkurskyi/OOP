import pytest

from report import InventoryReport, Report, SalesReport


def test_sales_report_has_total_in_footer():
    report = SalesReport({"Хліб": 120, "Молоко": 80})
    assert report.build() == (
        "Звіт про продажі\nХліб: 120\nМолоко: 80\nРазом: 200")


def test_inventory_report_uses_default_footer():
    report = InventoryReport({"Хліб": 10})
    assert report.build() == (
        "Звіт про склад\nХліб: 10 шт.\n--- кінець звіту ---")


def test_empty_data_gives_header_and_footer_only():
    assert SalesReport({}).build() == "Звіт про продажі\nРазом: 0"
    assert InventoryReport({}).build() == (
        "Звіт про склад\n--- кінець звіту ---")


def test_zero_amount_is_allowed():
    assert SalesReport({"Хліб": 0}).build().endswith("Разом: 0")


def test_abstract_report_cannot_be_created():
    with pytest.raises(TypeError):
        Report({})


def test_subclass_without_rows_cannot_be_created():
    class NoRows(Report):
        def header(self):
            return "H"

    with pytest.raises(TypeError):
        NoRows({})


def test_reports_share_one_template():
    for report in (SalesReport({"а": 1}), InventoryReport({"а": 1})):
        assert isinstance(report, Report)
        assert len(report.build().split("\n")) == 3


@pytest.mark.parametrize("data", [None, [1], {"а": -1}, {"а": "5"}, {1: 5}])
def test_invalid_data_raises_error(data):
    with pytest.raises(ValueError):
        SalesReport(data)
