from pydantic import BaseModel
from datetime import datetime
from typing import List


class ArticleSchema(BaseModel):
    title: str
    body: str
    tags: List[str]
    author: str
    published_at: datetime

    class Config:
        orm_mode = True
