from abc import ABC, abstractmethod
from typing import List, Dict, Any
from .models.product import Product


class BaseReport(ABC):
    """Абстрактный базовый класс для всех отчетов"""

    @abstractmethod
    def generate(self, products: List[Product]) -> List[Dict[str, Any]]:
        """Генерирует данные отчета из списка товаров"""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Возвращает название отчета"""
        pass