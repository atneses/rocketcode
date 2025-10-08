# Rocketcode

## How to run locally (Docker Compose)

1. Clone the repository and enter the project directory.
2. Verify .env file exists, check Environment variables section for more details.
3. Start the services with Docker Compose:
   docker compose up --build
4. The API will be available at http://localhost:8000


## Environment variables

Make sure to define the following variables in your `.env` file:

_Here is the example with default values_
```shell
    POSTGRES_USER=rocketuser
    POSTGRES_PASSWORD=rootpassword
    POSTGRES_DB=rocketdb
    POSTGRES_HOST=db
    POSTGRES_PORT=5432
    REDIS_HOST=redis
    REDIS_PORT=6379
    REDIS_DB=0
```

Check `.env` for more details.

## Request examples

**Create an article**
```bash
curl -X POST "http://localhost:8000/articles/" \
  -H "Content-Type: application/json" \
  -d '{"title": "My article", "body": "Content", "tags": ["tag1"], "author": "Author"}'
```

**Get an article**
```bash
curl "http://localhost:8000/articles/1"
```

##  Interactive API docs

Access the interactive API documentation at:
http://localhost:8000/docs


## How to run tests with pytest

1. Create a virtual environment with Python 3.13:
   ```bash
   python3.13 -m venv .venv
   source .venv/bin/activate
   ```
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your environment variables (see `.env.example`).
4. Run the tests with pytest:
   ```bash
   pytest
   ```


# Notes
## Authentication requirement was left out for simplicity, and the lack of time

> Autenticación (simple): API Key via header x-api-key (configurable). Puede omitirse
si el tiempo es limitado, pero documentar la decisión
