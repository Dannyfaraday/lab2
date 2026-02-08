# ST7 Calculator Application Dockerfile
FROM python:3.11-slim

# Set metadata
LABEL maintainer="st7@sne.com"
LABEL description="Simple calculator web application for CI/CD lab"

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    APP_VERSION=1.0.0

# Copy requirements first (for layer caching)
COPY requirements.txt .

# Install pip and dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
        python3-venv \
        python3-dev \
        build-essential \
        curl \
    && python -m ensurepip \
    && python -m pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get remove -y python3-dev build-essential curl \
    && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

# Copy application files
COPY app.py .

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8080/health')" || exit 1

# Run application
CMD ["python", "app.py"]
