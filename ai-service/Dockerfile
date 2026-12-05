FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY requirements.txt ./
# CPU-only torch first: the default PyPI wheel pulls the CUDA runtime, which is
# several GB and unnecessary here (embeddings run through Ollama).
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch \
    && pip install --no-cache-dir -r requirements.txt

# Runtime code and config only. Secrets and the virtualenv are excluded via
# .dockerignore; .env is supplied by Compose at run time.
COPY app ./app
COPY config ./config

EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
