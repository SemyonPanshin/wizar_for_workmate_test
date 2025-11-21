"""Тесты для PerformanceReport."""

import pytest

from reports import PerformanceReport


def test_performance_report_generate():
    """Тест генерации отчета по эффективности."""
    report = PerformanceReport()
    data = [
        {"position": "Backend Developer", "performance": "4.8"},
        {"position": "Backend Developer", "performance": "4.9"},
        {"position": "Frontend Developer", "performance": "4.6"},
        {"position": "QA Engineer", "performance": "4.5"},
    ]

    result = report.generate(data)

    assert len(result) == 3
    assert result[0]["position"] == "Backend Developer"
    assert result[0]["performance"] == 4.85
    assert result[1]["position"] == "Frontend Developer"
    assert result[1]["performance"] == 4.6
    assert result[2]["position"] == "QA Engineer"
    assert result[2]["performance"] == 4.5


def test_performance_report_sorted():
    """Тест того, что отчет сортируется по эффективности по убыванию."""
    report = PerformanceReport()
    data = [
        {"position": "Low", "performance": "4.0"},
        {"position": "High", "performance": "4.9"},
        {"position": "Medium", "performance": "4.5"},
    ]

    result = report.generate(data)

    assert result[0]["position"] == "High"
    assert result[0]["performance"] == 4.9
    assert result[1]["position"] == "Medium"
    assert result[1]["performance"] == 4.5
    assert result[2]["position"] == "Low"
    assert result[2]["performance"] == 4.0


def test_performance_report_handles_invalid_data():
    """Тест того, что отчет обрабатывает некорректные значения эффективности."""
    report = PerformanceReport()
    data = [
        {"position": "Developer", "performance": "4.8"},
        {"position": "Developer", "performance": "invalid"},
        {"position": "Developer", "performance": ""},
        {"position": "QA", "performance": "4.5"},
    ]

    result = report.generate(data)

    assert len(result) == 2
    assert result[0]["position"] == "Developer"
    assert result[0]["performance"] == 4.8
    assert result[1]["position"] == "QA"
    assert result[1]["performance"] == 4.5


def test_performance_report_missing_fields():
    """Тест того, что отчет обрабатывает отсутствующие поля position или performance."""
    report = PerformanceReport()
    data = [
        {"position": "Developer", "performance": "4.8"},
        {"position": "", "performance": "4.5"},
        {"name": "Anton"},
    ]

    result = report.generate(data)

    assert len(result) == 1
    assert result[0]["position"] == "Developer"
    assert result[0]["performance"] == 4.8


def test_performance_report_get_headers():
    """Тест того, что отчет возвращает правильные заголовки."""
    report = PerformanceReport()
    headers = report.get_headers()
    assert headers == ["position", "performance"]


def test_performance_report_empty_data():
    """Тест того, что отчет обрабатывает пустые данные."""
    report = PerformanceReport()
    result = report.generate([])
    assert result == []

