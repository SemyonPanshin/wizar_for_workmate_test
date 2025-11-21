"""Тесты для модуля загрузки данных."""

import csv
import tempfile
from pathlib import Path

import pytest

from main import load_csv_file, load_multiple_files


def test_load_csv_file_success():
    """Тест успешной загрузки CSV файла."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position", "performance"])
        writer.writeheader()
        writer.writerow({"name": "Anton", "position": "Developer", "performance": "4.5"})
        writer.writerow({"name": "Irina", "position": "QA", "performance": "4.7"})
        temp_path = f.name

    try:
        data = load_csv_file(temp_path)
        assert len(data) == 2
        assert data[0]["name"] == "Anton"
        assert data[0]["position"] == "Developer"
        assert data[0]["performance"] == "4.5"
        assert data[1]["name"] == "Irina"
    finally:
        Path(temp_path).unlink()


def test_load_csv_file_not_found():
    """Тест загрузки несуществующего файла вызывает FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_csv_file("nonexistent.csv")


def test_load_multiple_files():
    """Тест загрузки данных из нескольких файлов."""
    files = []
    try:
        for i in range(2):
            f = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
            writer = csv.DictWriter(f, fieldnames=["name", "position"])
            writer.writeheader()
            writer.writerow({"name": f"Person{i}", "position": f"Role{i}"})
            f.close()
            files.append(f.name)

        data = load_multiple_files(files)
        assert len(data) == 2
        assert data[0]["name"] == "Person0"
        assert data[1]["name"] == "Person1"
    finally:
        for file_path in files:
            Path(file_path).unlink()


def test_load_csv_strips_whitespace():
    """Тест того, что пробелы удаляются из значений CSV."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        writer.writerow({"name": "  Anton  ", "position": "  Developer  "})
        temp_path = f.name

    try:
        data = load_csv_file(temp_path)
        assert data[0]["name"] == "Anton"
        assert data[0]["position"] == "Developer"
    finally:
        Path(temp_path).unlink()

