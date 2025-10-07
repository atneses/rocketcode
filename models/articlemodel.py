from datetime import UTC, datetime

from sqlalchemy import ARRAY, Column, DateTime, Integer, String

from .base import Base


class ArticleModel(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    tags = Column(ARRAY(String))
    author = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now(UTC))
    updated_at = Column(DateTime, default=datetime.now(UTC))
    published_at = Column(DateTime, default=datetime.now(UTC))
