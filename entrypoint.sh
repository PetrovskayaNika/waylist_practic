#!/bin/sh
# Seed database (creates users/vehicles if missing) and start gunicorn
set -e

echo "Running DB seed..."
python -c "from app import seed_data; seed_data()"
echo "DB seed finished. Starting server..."

exec gunicorn -b 0.0.0.0:5000 app:app --workers 1
