from sqlalchemy import Column, Integer, String, DateTime, ARRAY
from .base import Base
from datetime import datetime


class ArticleModel(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(String, nullable=False)
    tags = Column(ARRAY(String))
    author = Column(String, nullable=False)
    published_at = Column(DateTime, default=datetime.utcnow)
