# Образ веб-приложения (Django + gunicorn)
FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DB_PATH=/app/data/db.sqlite3

# Docker CLI нужен проверке решений (tasks/judge.py запускает `docker run`).
# Сам демон не ставим: контейнер ходит в Docker хоста через /var/run/docker.sock.
COPY --from=docker:cli /usr/local/bin/docker /usr/local/bin/docker

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Собираем статику в образ (SECRET_KEY нужен только чтобы загрузились настройки)
RUN SECRET_KEY=build-only python manage.py collectstatic --noinput \
    && mkdir -p /app/data \
    && chmod +x docker/entrypoint.sh

EXPOSE 8000

RUN sed -i 's/\r$//' /app/docker/entrypoint.sh \
    && chmod +x /app/docker/entrypoint.sh

ENTRYPOINT ["/app/docker/entrypoint.sh"]
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "60"]
