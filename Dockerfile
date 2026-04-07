# Беремо легку версію Python
FROM python:3.12-slim

# Вказуємо робочу директорію всередині контейнера
WORKDIR /app

# Копіюємо файли
COPY todoapp.py .

# Команда для запуску вашого скрипта
CMD ["python", "todoapp.py"]
