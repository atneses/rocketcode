from typing import List

from fastapi import Query


class CommonArticleQueryParams:
    def __init__(self, pk):
        self.pk = pk


class PaginationParams:
    def __init__(self, skip: int = 0, limit: int = 10):
        self.skip = skip
        self.limit = limit


class ArticleFilterParams:
    def __init__(self, author: str = None, tags: List[str] = Query(default=None)):
        self.author = author
        self.tags = tags
