import pytest
import tempfile
import os
from src.file_reader import FileReader
from src.reports.models.product import Product


class TestFileReader:
    """Тесты для класса FileReader"""

    def test_read_single_csv(self):
        """Тест чтения одного CSV файла"""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8"""

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            temp_file = f.name

        try:
            products = FileReader.read_csv_files([temp_file])

            assert len(products) == 2
            assert products[0].name == "iphone 15 pro"
            assert products[0].brand == "apple"
            assert products[0].price == 999.0
            assert products[0].rating == 4.9

            assert products[1].name == "galaxy s23 ultra"
            assert products[1].brand == "samsung"
            assert products[1].price == 1199.0
            assert products[1].rating == 4.8

        finally:
            os.unlink(temp_file)

    def test_read_multiple_csv_files(self):
        """Тест чтения нескольких CSV файлов"""
        csv_content1 = """name,brand,price,rating
iphone 15 pro,apple,999,4.9"""

        csv_content2 = """name,brand,price,rating
galaxy s23 ultra,samsung,1199,4.8"""

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
            f1.write(csv_content1)
            temp_file1 = f1.name

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
            f2.write(csv_content2)
            temp_file2 = f2.name

        try:
            products = FileReader.read_csv_files([temp_file1, temp_file2])

            assert len(products) == 2
            brands = [p.brand for p in products]
            assert 'apple' in brands
            assert 'samsung' in brands

        finally:
            os.unlink(temp_file1)
            os.unlink(temp_file2)

    def test_file_not_found(self):
        """Тест обработки отсутствующего файла"""
        with pytest.raises(FileNotFoundError):
            FileReader.read_csv_files(['nonexistent_file.csv'])