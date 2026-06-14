FROM python:3.12-slim
WORKDIR /app/checkout_service
ENV PYTHONPATH=/app/checkout_service
COPY checkout_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY checkout_service/ .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
