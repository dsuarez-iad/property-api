FROM python:3.12-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Install dependencies (production only)
COPY pyproject.toml uv.lock* ./
RUN uv sync --no-dev --frozen --no-cache

# Copy source
COPY src/ ./src/

EXPOSE 8000

CMD ["uv", "run", "--no-dev", "uvicorn", "property.frameworks.fastapi.app:app", \
     "--host", "0.0.0.0", "--port", "8000"]
