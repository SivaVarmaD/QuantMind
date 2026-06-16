FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install .

COPY . .

EXPOSE 8000

CMD ["uvicorn", "quantmind.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
