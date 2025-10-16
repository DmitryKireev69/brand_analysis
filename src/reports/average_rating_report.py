from typing import List, Dict, Any
from collections import defaultdict
from .base_report import BaseReport
from .models.product import Product


class AverageRatingReport(BaseReport):
    """Отчет для средних рейтингов брендов"""

    def generate(self, products: List[Product]) -> List[Dict[str, Any]]:
        """Генерирует отчет по средним рейтингам"""
        brand_ratings = defaultdict(list)

        # Собираем все рейтинги для каждого бренда
        for product in products:
            brand_ratings[product.brand].append(product.rating)

        # Вычисляем средний рейтинг для каждого бренда
        report_data = []
        for brand, ratings in brand_ratings.items():
            avg_rating = sum(ratings) / len(ratings)
            report_data.append({
                'brand': brand,
                'average_rating': round(avg_rating, 2)
            })

        # Сортируем по среднему рейтингу в порядке убывания
        report_data.sort(key=lambda x: x['average_rating'], reverse=True)

        return report_data

    def get_name(self) -> str:
        """Возвращает название отчета"""
        return "average-rating"