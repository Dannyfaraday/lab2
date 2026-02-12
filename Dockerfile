FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

# Upgrade pip and install dependencies
RUN python -m pip install --upgrade pip setuptools wheel \
    && pip install --prefer-binary --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

COPY app.py .

EXPOSE 8080

CMD ["python", "app.py"]


