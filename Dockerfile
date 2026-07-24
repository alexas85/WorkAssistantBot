FROM python:3.11-slim

WORKDIR /app

# Копируем requirements.txt сначала (чтобы кэшировать слой зависимостей)
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь код проекта
COPY . .
# После COPY . .
RUN ls -R /app

# Команда запуска
CMD ["python", "main.py"]
