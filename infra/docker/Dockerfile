# Multi-stage build for production optimization
FROM python:3.14-slim AS base

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libjpeg-dev \
    libpng-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install "uv>=0.4"

WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock README.md ./

# Install dependencies (exact versions from uv.lock)
RUN uv export --frozen --no-dev --no-emit-project -o /tmp/requirements.txt && uv pip install --system -r /tmp/requirements.txt

# Development stage
FROM base AS development

# Dev-only tools (django-debug-toolbar, django-extensions, dj-control-room, ...)
# live in pyproject.toml's [dependency-groups].dev and are only added to
# INSTALLED_APPS when DEBUG=True (see config/conf/installed_apps.py) — but
# `docker compose` runs with DEBUG=True, so this image needs them installed
# too, unlike the production stage below.
RUN uv export --frozen --all-groups --no-emit-project -o /tmp/requirements-dev.txt && uv pip install --system -r /tmp/requirements-dev.txt

# Copy source code
COPY . .

# Create app user
RUN useradd -m -u 1000 appuser && \
    mkdir -p /app/src/staticfiles /app/src/media && \
    chown -R appuser:appuser /app && \
    chmod -R 755 /app/src/staticfiles && \
    chmod -R 775 /app/src/media

USER appuser

EXPOSE 8000

# Development command with auto-reload
CMD ["sh", "-c", "python src/manage.py migrate && python src/manage.py create_bucket && gunicorn config.asgi:application -k uvicorn_worker.UvicornWorker --bind 0.0.0.0:8000 --workers 3"]

# Production stage
FROM base AS production

# Copy source code
COPY . .

# Create app user
RUN useradd -m -u 1000 appuser && \
    mkdir -p /app/src/staticfiles /app/src/media && \
    chown -R appuser:appuser /app && \
    chmod -R 755 /app/src/staticfiles && \
    chmod -R 775 /app/src/media

USER appuser

EXPOSE 8000

# Collect static files
RUN python src/manage.py collectstatic --noinput

# Production command with migrations and gunicorn
CMD ["sh", "-c", "python src/manage.py migrate && python src/manage.py create_bucket && gunicorn config.asgi:application -k uvicorn_worker.UvicornWorker --bind 0.0.0.0:8000 --workers 3"]
