import argparse
from tabulate import tabulate
from src.file_reader import FileReader
from src.reports.average_rating_report import AverageRatingReport


def get_report_class(report_name: str):
    """Возвращает класс отчета по имени"""
    reports = {
        'average-rating': AverageRatingReport
    }

    if report_name not in reports:
        raise ValueError(
            f"Неизвестный отчет: {report_name}. Доступные отчеты: {list(reports.keys())}")

    return reports[report_name]


def main():
    """Основная функция для запуска скрипта"""
    parser = argparse.ArgumentParser(description='Инструмент для анализа рейтингов брендов')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV файлам')
    parser.add_argument('--report', required=True, help='Тип отчета для генерации')

    args = parser.parse_args()

    try:
        # Получаем соответствующий класс отчета
        report_class = get_report_class(args.report)
        report = report_class()

        # Читаем данные из файлов
        products = FileReader.read_csv_files(args.files)

        if not products:
            print("В предоставленных файлах не найдено данных.")
            return

        # Генерируем отчет
        report_data = report.generate(products)

        # Выводим отчет
        if report_data:
            print(f"\n{report.get_name().replace('-', ' ').title()} Report:")
            print(tabulate(report_data, headers='keys', tablefmt='grid'))
        else:
            print("Нет данных для отображения в отчете.")

    except FileNotFoundError as e:
        print(f"Ошибка: Файл не найден - {e}")
    except ValueError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")


if __name__ == '__main__':
    main()