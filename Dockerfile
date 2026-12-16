FROM python:3.12-slim

WORKDIR /app

# Конфігурація передається через змінні оточення, без пакування .env в образ.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# Залежності ставляться окремим шаром до копіювання коду, щоб Docker кешував pip install.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Процес усередині контейнера працює від непривілейованого користувача app, не від root.
RUN useradd --create-home --uid 1000 app && chown -R app:app /app
USER app

# Оголошуємо порт і запускаємо сервіс тією самою командою, що й make run.
EXPOSE 8000
CMD ["python", "-m", "app"]
