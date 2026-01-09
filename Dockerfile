FROM python:3.11-slim

# Prevents Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
# Ensures print statements show up in Docker logs
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

RUN python -m venv /opt/venv
RUN . /opt/venv/bin/activate

# Copy and install dependencies first (better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your project code
COPY . .

RUN python manage.py collectstatic --noinput

# Create a non-root user (security requirement)
RUN addgroup --system appgroup && adduser --system --group appuser

# Give that user ownership of the app
RUN chown -R appuser:appgroup /app

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

# Switch to that user (no longer running as root)
USER appuser

# Tell Docker which port your app uses
EXPOSE 8000

# Command to run your app
ENTRYPOINT ["./entrypoint.sh"]
CMD ["uvicorn", "ticket_api.asgi:application", "--host", "0.0.0.0", "--port", "8000"]