# Инструмент анализа рейтингов брендов

Python скрипт для анализа рейтингов брендов из CSV файлов.

## Возможности

- Чтение нескольких CSV файлов с данными о товарах
- Генерация отчетов по средним рейтингам брендов
- Вывод результатов в форматированных таблицах
- Легкое добавление новых типов отчетов
- Полная изоляция с помощью Docker

###Запуск через Docker

```bash
# Клонироуем проект и собираем Docker образ
docker build -t brand-analysis .

# Запуск с примером данных
docker run --rm brand-analysis

# Для запуска с монтированием своих фалов
# создается директория data в текущем месте в нее ложим csv файлы 
# далее в параметре указываем названия наших файлов -files data/mok1.csv data/mok2.csv
docker run --rm -v $(pwd)/data:/app/data brand-analysis python -m src.main --files data/sample1.csv --report average-rating

# Для тестов
docker run --rm brand-analysis python -m pytest tests/ -v

# Для отладки (интерактивный режим)
docker run --rm -it brand-analysis sh