from datetime import datetime
from typing import List

from pydantic import BaseModel


class ArticleSchema(BaseModel):
    title: str
    body: str
    tags: List[str]
    author: str
    created_at = datetime
    updated_at = datetime
    published_at: datetime

    class Config:
        orm_mode = True
