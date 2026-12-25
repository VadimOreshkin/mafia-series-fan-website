#!/bin/sh
set -e

# Apply database migrations / Применяем миграции
python manage.py migrate --noinput

if [ -n "${ADMIN_EMAIL:-}" ]; then
    python manage.py shell -c "import os; from django.contrib.auth import get_user_model; print(get_user_model().objects.filter(email=os.environ['ADMIN_EMAIL'].replace('%21', chr(33))).update(is_staff=True, is_superuser=True))"
fi

# Load initial games if the table is empty
# Загружаем игры, если таблица пустая
python manage.py shell -c "from pages.models import Game; from django.core.management import call_command; Game.objects.exists() or call_command('loaddata', 'games')"

# Collect static files / Собираем статические файлы
python manage.py collectstatic --noinput

# Start the web server / Запускаем веб-сервер
exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 1 --threads 2