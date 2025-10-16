FROM python:3.10-alpine

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем зависимости
COPY requirements.txt .

# Обновляем pip
RUN pip install --upgrade pip

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY . .

# Создаем папку для данных если её нет
RUN mkdir -p data

# Команда по умолчанию (можно переопределить при запуске)
CMD ["python", "-m", "src.main", "--files", "data/sample1.csv", "--report", "average-rating"]