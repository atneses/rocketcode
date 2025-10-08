import json
from typing import Dict, Optional

from client import Client
from schemas.article import ArticleSchema
from utils import serialize_date_time


def get_article_from_cache(
    article_id: int,
    client: Optional[Client] = None,
) -> Optional[ArticleSchema]:
    if client is None:
        client = Client()

    data = client.get(article_id)

    if data is None:
        return None

    json_data = json.loads(data)

    return ArticleSchema(**json_data)


def set_article_in_cache(
    article_id: int,
    article_data: Dict[str, str],
    client: Optional[Client] = None,
    ttl=60,
) -> None:
    if client is None:
        client = Client()

    client.set(
        article_id, json.dumps(article_data, default=serialize_date_time), ex=ttl
    )


def invalidate_article_in_cache(
    article_id: int,
    client: Optional[Client] = None,
) -> None:
    if client is None:
        client = Client()

    client.invalidate(article_id)
