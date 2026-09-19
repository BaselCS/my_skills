---
id: fastapi-docker-containerization
name: FastAPI Production Docker Containerization
framework: fastapi
version: 1.0.0
triggers:
  dependency_contains:
  - fastapi
  - uvicorn
  file_patterns:
  - '**/*.py'
conflicts_with: []
tokens_budget: 507
---

# FastAPI Production Docker Containerization

## Architecture Overview
Multi-stage, distroless / non-root Docker build for production FastAPI applications with layer caching, security hardening, and process supervision.

## Production Multi-Stage Dockerfile
```dockerfile
# Stage 1: Build & dependency resolution
FROM python:3.11-slim AS builder

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

RUN pip install --no-cache-dir uv

COPY pyproject.toml requirements.txt ./
RUN uv pip install --system -r requirements.txt

# Stage 2: Runtime image
FROM python:3.11-slim AS runtime

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PORT=8000

# Create unprivileged non-root user
RUN groupadd -g 1001 appgroup && \
    useradd -u 1001 -g appgroup -s /bin/sh appuser

COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --chown=appuser:appgroup ./app /app/app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/healthz || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4", "--log-level", "info"]
```

## Production Docker Compose
```yaml
version: '3.8'
services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/appdb
      - REDIS_URL=redis://redis:6379/0
    restart: always
    stop_grace_period: 20s
```
