FROM python:3.12-slim

# 1. Simple working directory
WORKDIR /app

# 2. Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3. Copy your flattened project into /app
COPY . .

# 4. Create user and set permissions
RUN useradd -m appuser && chown -R appuser:appuser /app
ENV DATABASE_PATH=/tmp/db.sqlite3
USER appuser

# 5. Healthcheck
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
CMD curl --fail http://localhost:8000/ || exit 1

EXPOSE 8000

# 6. Boot with the correct flattened path AND the security fix
CMD ["gunicorn", "--worker-tmp-dir", "/dev/shm", "main.wsgi:application", "--bind", "0.0.0.0:8000"]
