## ---------------------------- Builder Stage ---------------------------- ##
FROM python:3.13-bookworm AS builder

RUN apt-get update && apt-get install --no-install-recommends -y \
    build-essential \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

ADD https://astral.sh/uv/install.sh /install.sh
RUN chmod -R 755 /install.sh && /install.sh && rm /install.sh

# Set up the UV environment path correctly
ENV PATH="/root/.local/bin:${PATH}"

WORKDIR /app

COPY ./pyproject.toml .

RUN uv sync

## ---------------------------- Production Stage ---------------------------- ##
FROM python:3.13-slim-bookworm AS production

RUN useradd --create-home appuser
USER appuser

WORKDIR /app

COPY ./app ./app
COPY --from=builder /app/.venv .venv

ENV PATH="/app/.venv/bin:${PATH}"

# Expose the specified port for FastAPI
EXPOSE $PORT

CMD [ "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" ]