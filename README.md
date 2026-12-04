# Docker User Registration Using FastAPI

FastAPI + PostgreSQL 16 + SQLAlchemy + Alembic, run with Docker Compose.
A GitHub Actions workflow tests the code and pushes the image to Docker Hub.

## Run
    docker compose build app
    docker compose up -d db
    docker compose exec db pg_isready -U admin -d UserDetails
    docker compose run --rm app alembic upgrade head
    docker compose up -d
    docker compose ps

Swagger UI: http://localhost:8000/docs

## Tests
    docker compose exec app python -m pytest -vv -s -p no:cacheprovider tests/test_users.py

## Stop
    docker compose down      # keeps the database volume
