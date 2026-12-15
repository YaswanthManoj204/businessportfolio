#!/usr/bin/env bash
set -o errexit

# 1. Build React frontend
npm --prefix frontend ci
npm --prefix frontend run build

# 2. Install Python dependencies
pip install -r backend/requirements.txt

# 3. Collect static files & run PostgreSQL migrations
python backend/manage.py collectstatic --noinput
python backend/manage.py migrate --noinput
