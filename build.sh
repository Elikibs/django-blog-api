#!/usr/bin/env bash
set -e

# install deps (Render will normally do this, but explicit is fine)
python -m pip install -r requirements.txt

# collect static files (no input)
python manage.py collectstatic --noinput

# run migrations (optional here; see notes)
python manage.py migrate --noinput
