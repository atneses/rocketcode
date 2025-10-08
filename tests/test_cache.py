import json

from cache import (
    get_article_from_cache,
    invalidate_article_in_cache,
    set_article_in_cache,
)


def test_article_from_cache(dummy_article_schema, mock_client):
    mock_client.get.return_value = dummy_article_schema

    result = get_article_from_cache(1, client=mock_client)

    assert result == dummy_article_schema


def test_set_article_in_cache(dummy_article_schema, mock_client):
    set_article_in_cache(1, dummy_article_schema, client=mock_client, ttl=120)
    mock_client.set.assert_called_once_with(1, json.dumps(dummy_article_schema), ex=120)


def test_invalidate_article_in_cache_calls_invalidate(mock_client):
    invalidate_article_in_cache(1, client=mock_client)
    mock_client.invalidate.assert_called_once_with(1)
