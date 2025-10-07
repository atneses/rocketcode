from datetime import UTC, datetime

from sqlalchemy import ARRAY, Column, DateTime, Integer, String
from sqlalchemy.schema import UniqueConstraint

from .base import Base


class ArticleModel(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    tags = Column(ARRAY(String))
    author = Column(String, nullable=False, index=True)
    published_at = Column(DateTime, default=datetime.now(UTC), index=True)
    created_at = Column(DateTime, default=datetime.now(UTC))
    updated_at = Column(DateTime, default=datetime.now(UTC))

    __table_args__ = (UniqueConstraint(title, author, name="uq_title_author"),)
