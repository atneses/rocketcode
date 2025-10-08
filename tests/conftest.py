from copy import deepcopy
from datetime import UTC, datetime
from typing import Dict
from unittest.mock import MagicMock

import pytest
from sqlalchemy import ARRAY, Column, DateTime, Integer, String

from models.base import Base
from schemas.article import ArticleSchema

article_data = {
    "id": 1,
    "title": "Test Article",
    "body": "This is a test article.",
    "tags": ["test", "article"],
    "author": "Author Name",
    "published_at": datetime(2024, 6, 1, 12, 0, 0),
    "created_at": datetime(2024, 6, 1, 12, 0, 0),
    "updated_at": datetime(2024, 6, 1, 12, 0, 0),
}


class ArticleDummyModel(Base):
    __tablename__ = "dummy"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    tags = Column(ARRAY(String))
    author = Column(String, nullable=False, index=True)
    published_at = Column(DateTime, default=datetime.now(UTC), index=True)
    created_at = Column(DateTime, default=datetime.now(UTC))
    updated_at = Column(DateTime, default=datetime.now(UTC))


@pytest.fixture
def get_dummy_model_instance() -> ArticleDummyModel:
    return ArticleDummyModel(**article_data)


@pytest.fixture
def mock_client():
    return MagicMock()


@pytest.fixture
def article_data_iso_format() -> Dict[str, str]:
    data = deepcopy(article_data)
    data["published_at"] = data["published_at"].isoformat()
    data["created_at"] = data["created_at"].isoformat()
    data["updated_at"] = data["updated_at"].isoformat()

    return data


@pytest.fixture
def dummy_article_schema() -> ArticleSchema:
    return ArticleSchema(**article_data)


@pytest.fixture
def article_data_fixture() -> Dict[str, str]:
    return article_data
