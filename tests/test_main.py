"""Тесты для CLI функциональности main.py."""

import csv
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from main import main


def test_main_success(capsys):
    """Тест успешного выполнения главного скрипта."""
    files = []
    try:
        # Создаем тестовый CSV файл
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "position", "completed_tasks", "performance", "skills", "team", "experience_years"]
        )
        writer.writeheader()
        writer.writerow({
            "name": "Anton Medvedev",
            "position": "Backend Developer",
            "completed_tasks": "45",
            "performance": "4.8",
            "skills": "Python",
            "team": "API Team",
            "experience_years": "5"
        })
        writer.writerow({
            "name": "Irina Vagina",
            "position": "Backend Developer",
            "completed_tasks": "50",
            "performance": "4.9",
            "skills": "Java",
            "team": "API Team",
            "experience_years": "6"
        })
        f.close()
        files.append(f.name)

        with patch.object(sys, "argv", ["main.py", "--files", f.name, "--report", "performance"]):
            main()

        captured = capsys.readouterr()
        assert "Backend Developer" in captured.out
        assert "4.85" in captured.out or "4.8" in captured.out
        assert captured.err == ""

    finally:
        for file_path in files:
            Path(file_path).unlink()


def test_main_file_not_found(capsys):
    """Тест главного скрипта с несуществующим файлом."""
    with patch.object(sys, "argv", ["main.py", "--files", "nonexistent.csv", "--report", "performance"]):
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert "Ошибка" in captured.err
        assert "не найден" in captured.err


def test_main_unknown_report(capsys):
    """Тест главного скрипта с неизвестным отчетом."""
    files = []
    try:
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        writer = csv.DictWriter(f, fieldnames=["name", "position", "performance"])
        writer.writeheader()
        writer.writerow({"name": "Anton", "position": "Dev", "performance": "4.5"})
        f.close()
        files.append(f.name)

        with patch.object(sys, "argv", ["main.py", "--files", f.name, "--report", "unknown"]):
            with pytest.raises(SystemExit):
                main()
            captured = capsys.readouterr()
            assert "Ошибка" in captured.err
            assert "Неизвестный отчет" in captured.err

    finally:
        for file_path in files:
            Path(file_path).unlink()


def test_main_empty_data(capsys):
    """Тест главного скрипта с пустым CSV файлом."""
    files = []
    try:
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        writer = csv.DictWriter(f, fieldnames=["name", "position", "performance"])
        writer.writeheader()
        f.close()
        files.append(f.name)

        with patch.object(sys, "argv", ["main.py", "--files", f.name, "--report", "performance"]):
            main()
            captured = capsys.readouterr()
            assert "Предупреждение" in captured.err
            assert "не найдено данных" in captured.err

    finally:
        for file_path in files:
            Path(file_path).unlink()

