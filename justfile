
help:
    just --list

setup:
    uv sync

test:
    uv run pytest

db-up:
    docker compose up -d

db-down:
    docker compose down

db-logs:
    docker compose logs -f postgres