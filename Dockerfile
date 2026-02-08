# ST7 Calculator Application Dockerfile
FROM python:3.11-slim

LABEL maintainer="st7@sne.com"
LABEL description="Simple calculator web application for CI/CD lab"

WORKDIR /app

ENV PYTHONUNBUFFERED=1

# Copy requirements first
COPY requirements.txt .

# Upgrade pip and install Python deps ONLY
RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app.py .

EXPOSE 8080

CMD ["python", "app.py"]
