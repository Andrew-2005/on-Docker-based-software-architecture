FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PORT=8081
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY core ./core
COPY adapters ./adapters
COPY config ./config
CMD ["sh", "-c", "exec uvicorn config.main:app --host 0.0.0.0 --port ${PORT}"]
