FROM python:3.12-slim
WORKDIR /app/payment_service
ENV PYTHONPATH=/app/payment_service
COPY payment_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY payment_service/ .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
