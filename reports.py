"""Модуль для генерации различных отчетов по сотрудникам."""

from abc import ABC, abstractmethod
from collections import defaultdict
from typing import List, Dict, Any


class BaseReport(ABC):
    """Базовый абстрактный класс для всех типов отчетов."""

    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет на основе данных о сотрудниках.

        Args:
            data: Список словарей с данными о сотрудниках

        Returns:
            Список словарей, представляющих строки отчета
        """
        pass

    @abstractmethod
    def get_headers(self) -> List[str]:
        """
        Возвращает заголовки колонок для отчета.

        Returns:
            Список строк с названиями колонок
        """
        pass


class PerformanceReport(BaseReport):
    """Отчет, показывающий среднюю эффективность по позициям."""

    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет по эффективности, сгруппированный по позициям.

        Args:
            data: Список словарей с данными о сотрудниках

        Returns:
            Список словарей с позицией и средней эффективностью,
            отсортированный по эффективности (по убыванию)
        """
        position_performance = defaultdict(list)

        for employee in data:
            position = employee.get("position")
            performance = employee.get("performance")

            if position and performance is not None:
                try:
                    performance_float = float(performance)
                    position_performance[position].append(performance_float)
                except (ValueError, TypeError):
                    continue

        report_data = []
        for position, performances in position_performance.items():
            avg_performance = sum(performances) / len(performances)
            report_data.append({
                "position": position,
                "performance": round(avg_performance, 2)
            })

        # Сортируем по эффективности (по убыванию), затем по названию позиции (по возрастанию)
        report_data.sort(key=lambda x: (-x["performance"], x["position"]))

        return report_data

    def get_headers(self) -> List[str]:
        """Возвращает заголовки колонок для отчета по эффективности."""
        return ["position", "performance"]

