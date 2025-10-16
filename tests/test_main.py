import pytest
from src.main import get_report_class


class TestMain:
    """Тесты для основного модуля"""

    def test_get_report_class_valid(self):
        """Тест получения корректного класса отчета"""
        report_class = get_report_class('average-rating')
        from src.reports.average_rating_report import AverageRatingReport
        assert report_class == AverageRatingReport

    def test_get_report_class_invalid(self):
        """Тест обработки некорректного имени отчета"""
        with pytest.raises(ValueError, match="Неизвестный отчет"):
            get_report_class('invalid-report')