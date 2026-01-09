#!/bin/bash

# Run migrations
python manage.py migrate

# Create superuser if it doesn't exist
python manage.py createsuperuser --noinput --username admin --email admin@example.com || true

# Start the server
exec "$@"