#!/bin/sh
set -e

# Папка для временных файлов проверки должна существовать
# (она же примонтирована с хоста по тому же пути — см. docker-compose.yml)
if [ -n "$TMPDIR" ]; then
    mkdir -p "$TMPDIR"
fi

python manage.py migrate --noinput

exec "$@"
