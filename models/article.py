from .base import Base
from datetime import datetime


class Article(Base):
    title: str
    body: str
    tags: list[str]
    author: str
    published_at: datetime
