"""Тесты для ReportFactory."""

import pytest

from main import ReportFactory
from reports import BaseReport, PerformanceReport


def test_create_performance_report():
    """Тест создания отчета по эффективности."""
    report = ReportFactory.create("performance")
    assert isinstance(report, PerformanceReport)


def test_create_unknown_report():
    """Тест создания неизвестного отчета вызывает ValueError."""
    with pytest.raises(ValueError, match="Неизвестный отчет"):
        ReportFactory.create("unknown_report")


def test_create_report_case_insensitive():
    """Тест того, что названия отчетов не чувствительны к регистру."""
    report1 = ReportFactory.create("performance")
    report2 = ReportFactory.create("PERFORMANCE")
    report3 = ReportFactory.create("Performance")

    assert isinstance(report1, PerformanceReport)
    assert isinstance(report2, PerformanceReport)
    assert isinstance(report3, PerformanceReport)


def test_register_new_report():
    """Тест регистрации нового типа отчета."""

    class TestReport(BaseReport):
        def generate(self, data):
            return []

        def get_headers(self):
            return ["test"]

    ReportFactory.register("test", TestReport)
    report = ReportFactory.create("test")
    assert isinstance(report, TestReport)

