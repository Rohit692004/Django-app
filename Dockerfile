FROM python:3.12-slim-bookworm

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your code into the container
COPY . .

# Create a non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app

ENV DATABASE_PATH=/tmp/db.sqlite3
# Switch to the non-root user
USER appuser

# Satisfy Checkov Security Scanner intelligently
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD bash -c 'echo > /dev/tcp/localhost/8000' || exit 1

EXPOSE 8000

# Run Django, forcing it to listen on all interfaces
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "main.wsgi:application"]
