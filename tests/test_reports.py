import pytest
from src.reports.average_rating_report import AverageRatingReport
from src.reports.models.product import Product


class TestAverageRatingReport:
    """Тесты для класса AverageRatingReport"""

    def setup_method(self):
        """Настройка перед каждым тестом"""
        self.report = AverageRatingReport()

    def test_generate_report_single_brand(self):
        """Тест генерации отчета для одного бренда"""
        products = [
            Product("iphone 15", "apple", 999, 4.9),
            Product("iphone 14", "apple", 899, 4.8),
            Product("macbook", "apple", 1999, 4.7)
        ]

        result = self.report.generate(products)

        assert len(result) == 1
        assert result[0]['brand'] == 'apple'
        assert result[0]['average_rating'] == 4.8  # (4.9 + 4.8 + 4.7) / 3

    def test_generate_report_multiple_brands(self):
        """Тест генерации отчета для нескольких брендов"""
        products = [
            Product("iphone 15", "apple", 999, 5.0),
            Product("galaxy s23", "samsung", 1199, 4.5),
            Product("redmi note", "xiaomi", 199, 4.0),
            Product("iphone 14", "apple", 899, 4.8)
        ]

        result = self.report.generate(products)

        assert len(result) == 3

        # Проверяем сортировку (по убыванию)
        assert result[0]['brand'] == 'apple'
        assert result[0]['average_rating'] == 4.9  # (5.0 + 4.8) / 2

        assert result[1]['brand'] == 'samsung'
        assert result[1]['average_rating'] == 4.5

        assert result[2]['brand'] == 'xiaomi'
        assert result[2]['average_rating'] == 4.0

    def test_generate_report_empty_list(self):
        """Тест генерации отчета из пустого списка"""
        products = []

        result = self.report.generate(products)

        assert len(result) == 0

    def test_get_name(self):
        """Тест получения названия отчета"""
        assert self.report.get_name() == "average-rating"