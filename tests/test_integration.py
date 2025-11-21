"""Интеграционные тесты для полного рабочего процесса."""

import csv
import tempfile
from pathlib import Path

import pytest

from main import load_multiple_files, ReportFactory


def test_full_workflow():
    """Тест полного рабочего процесса от загрузки файлов до генерации отчета."""
    files = []
    try:
        # Создаем первый файл
        f1 = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        writer = csv.DictWriter(
            f1,
            fieldnames=["name", "position", "completed_tasks", "performance", "skills", "team", "experience_years"]
        )
        writer.writeheader()
        writer.writerow({
            "name": "Alex Ivanov",
            "position": "Backend Developer",
            "completed_tasks": "45",
            "performance": "4.8",
            "skills": "Python, Django",
            "team": "API Team",
            "experience_years": "5"
        })
        writer.writerow({
            "name": "Tom Anderson",
            "position": "Backend Developer",
            "completed_tasks": "49",
            "performance": "4.9",
            "skills": "Go, Microservices",
            "team": "API Team",
            "experience_years": "7"
        })
        f1.close()
        files.append(f1.name)

        # Создаем второй файл
        f2 = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        writer = csv.DictWriter(
            f2,
            fieldnames=["name", "position", "completed_tasks", "performance", "skills", "team", "experience_years"]
        )
        writer.writeheader()
        writer.writerow({
            "name": "Maria Petrova",
            "position": "Frontend Developer",
            "completed_tasks": "38",
            "performance": "4.7",
            "skills": "React, TypeScript",
            "team": "Web Team",
            "experience_years": "4"
        })
        f2.close()
        files.append(f2.name)

        # Загружаем данные
        data = load_multiple_files(files)
        assert len(data) == 3

        # Генерируем отчет
        report = ReportFactory.create("performance")
        result = report.generate(data)

        # Проверяем результаты
        assert len(result) == 2
        assert result[0]["position"] == "Backend Developer"
        assert result[0]["performance"] == 4.85  # (4.8 + 4.9) / 2
        assert result[1]["position"] == "Frontend Developer"
        assert result[1]["performance"] == 4.7

    finally:
        for file_path in files:
            Path(file_path).unlink()

