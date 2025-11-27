# Используем официальный легкий образ Python
FROM python:3.11-slim

# Устанавливаем рабочую директорию
WORKDIR /app

# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

# Копируем файл с зависимостями
COPY requirements.txt /app/

# Устанавливаем зависимости Python
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь исходный код проекта
COPY . /app/

# Создаем необходимые директории
RUN mkdir -p /app/uploads /app/outputs

# Открываем порт, который использует Gradio
EXPOSE 7860

# Создаем переменные окружения для Gradio
ENV GRADIO_SERVER_NAME="0.0.0.0"
ENV GRADIO_SERVER_PORT=7860

# Запускаем приложение
CMD ["python", "app.py"]
