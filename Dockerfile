FROM python:3.10-slim

WORKDIR /app

# Копируем зависимости и ставим их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# --- ДИАГНОСТИКА: УДАЛИТЬ ПОСЛЕ ИСПРАВЛЕНИЯ ---
# 1. Смотрим, есть ли папка handlers и что в ней
RUN ls -la /app/handlers/
# 2. Смотрим содержимое файла objects_menu.py
RUN cat /app/handlers/objects_menu.py
# 3. (Опционально) Смотрим структуру всего проекта
# RUN ls -R /app
# ----------------------------------------------

CMD ["python", "main.py"]

