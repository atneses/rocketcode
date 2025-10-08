import json

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from testcontainers.postgres import PostgresContainer

from main import app, get_db
from models import Base


@pytest.fixture(scope="session")
def pg_container():
    with PostgresContainer("postgres:13") as postgres:
        engine = create_engine(postgres.get_connection_url())
        Base.metadata.create_all(engine)
        TestingSessionLocal = sessionmaker(bind=engine)
        yield engine, TestingSessionLocal


@pytest.fixture
def client(pg_container):
    engine, TestingSessionLocal = pg_container

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


def test_create_and_get_article(client, dummy_article_schema):
    post_data = json.loads(dummy_article_schema.model_dump_json())

    response = client.post("/articles/", json=post_data)
    assert response.status_code == 201
