
# Базовый образ с Python
FROM python:3.12-slim

# Рабочая директория внутри контейнера
WORKDIR /app

# Копируем список зависимостей
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код приложения
COPY app.py .

# Документируем порт приложения
EXPOSE 5000

# Команда запуска приложения
CMD ["python", "app.py"]

