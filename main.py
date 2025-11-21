#!/usr/bin/env python3
"""Главный скрипт для генерации отчетов по сотрудникам."""

import argparse
import csv
import sys
from pathlib import Path
from typing import List, Dict, Any

from tabulate import tabulate

from reports import BaseReport, PerformanceReport

__all__ = ["load_csv_file", "load_multiple_files", "ReportFactory", "main"]


def load_csv_file(file_path: str) -> List[Dict[str, Any]]:
    """Загружает данные о сотрудниках из CSV файла."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {file_path}")

    if not path.is_file():
        raise IOError(f"Путь не является файлом: {file_path}")

    data = []
    with open(path, "r", encoding="utf-8") as f:
        # Определяем разделитель (запятая или табуляция)
        sample = f.read(1024)
        f.seek(0)
        sniffer = csv.Sniffer()
        delimiter = sniffer.sniff(sample).delimiter

        reader = csv.DictReader(f, delimiter=delimiter)
        for row in reader:
            # Убираем пробелы из всех значений
            cleaned_row = {k.strip(): v.strip() if v else v for k, v in row.items()}
            data.append(cleaned_row)

    return data


def load_multiple_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """Загружает данные о сотрудниках из нескольких CSV файлов."""
    all_data = []
    for file_path in file_paths:
        file_data = load_csv_file(file_path)
        all_data.extend(file_data)
    return all_data


class ReportFactory:
    """Фабрика для создания экземпляров отчетов."""

    _reports: Dict[str, type[BaseReport]] = {
        "performance": PerformanceReport,
    }

    @classmethod
    def create(cls, report_name: str) -> BaseReport:
        """Создает экземпляр отчета по имени."""
        report_class = cls._reports.get(report_name.lower())

        if report_class is None:
            available = ", ".join(cls._reports.keys())
            raise ValueError(
                f"Неизвестный отчет: '{report_name}'. "
                f"Доступные отчеты: {available}"
            )

        return report_class()

    @classmethod
    def register(cls, name: str, report_class: type[BaseReport]) -> None:
        """Регистрирует новый тип отчета."""
        cls._reports[name.lower()] = report_class


def main():
    """Главная точка входа скрипта."""
    parser = argparse.ArgumentParser(
        description="Генерация отчетов из CSV файлов с данными о сотрудниках"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Один или несколько CSV файлов с данными о сотрудниках"
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчета для генерации"
    )

    args = parser.parse_args()

    try:
        # Загружаем данные из всех файлов
        data = load_multiple_files(args.files)

        if not data:
            print("Предупреждение: В указанных файлах не найдено данных.", file=sys.stderr)
            return

        # Создаем отчет
        report = ReportFactory.create(args.report)

        # Генерируем данные отчета
        report_data = report.generate(data)

        if not report_data:
            print("Предупреждение: Отчет пуст.", file=sys.stderr)
            return

        # Выводим отчет
        headers = report.get_headers()
        table = [[row.get(header) for header in headers] for row in report_data]
        print(tabulate(table, headers=headers, tablefmt="simple", showindex=range(1, len(table) + 1)))

    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
