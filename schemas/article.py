from datetime import UTC, datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class ArticleSchema(BaseModel):
    title: str
    body: str
    tags: List[str]
    author: str
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(UTC))
    published_at: datetime

    class Config:
        orm_mode = True


class ArticleUpdateSchema(BaseModel):
    title: Optional[str] = None
    body: Optional[str] = None
    tags: Optional[List[str]] = None
    author: Optional[str] = None
    published_at: Optional[datetime] = None

    class Config:
        orm_mode = True
