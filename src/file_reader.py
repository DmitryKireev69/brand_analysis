import csv
import os
from typing import List
from src.reports.models.product import Product


class FileReader:
    """Класс для чтения данных о товарах из CSV файлов"""

    @staticmethod
    def read_csv_files(file_paths: List[str]) -> List[Product]:
        """Читает несколько CSV файлов и возвращает список товаров"""
        all_products = []

        for file_path in file_paths:
            # Преобразуем относительный путь в абсолютный
            abs_file_path = FileReader._get_absolute_path(file_path)
            products = FileReader._read_single_csv(abs_file_path)
            all_products.extend(products)

        return all_products

    @staticmethod
    def _get_absolute_path(file_path: str) -> str:
        """Преобразует относительный путь в абсолютный относительно корня проекта"""
        if os.path.isabs(file_path):
            return file_path

        # Получаем корневую директорию проекта (на два уровня выше от src/file_reader.py)
        current_file_dir = os.path.dirname(os.path.abspath(__file__))  # папка src
        project_root = os.path.dirname(current_file_dir)  # папка brand_analysis

        # Строим путь относительно корня проекта
        return os.path.join(project_root, file_path)

    @staticmethod
    def _read_single_csv(file_path: str) -> List[Product]:
        """Читает один CSV файл и возвращает список товаров"""
        products = []

        print(f"Пытаюсь открыть файл: {file_path}")  # Для отладки

        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                product = Product.from_dict(row)
                products.append(product)

        return products