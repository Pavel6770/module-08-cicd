# Используем легкий образ Python
FROM python:3.9-alpine

# Устанавливаем рабочую директорию
WORKDIR /app

# Устанавливаем зависимости
RUN pip install --no-cache-dir pyyaml==6.0.1 prometheus_client==0.19.0

# Копируем скрипт экспортера
COPY dummy_exporter.py .

# Открываем порт
EXPOSE 9510

# Запускаем экспортер
CMD ["python", "dummy_exporter.py"]
