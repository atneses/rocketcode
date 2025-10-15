from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from fastapi.params import Depends
from sqlalchemy import desc, or_
from sqlalchemy.orm import Session

from cache import (
    get_article_from_cache,
    invalidate_article_in_cache,
    set_article_in_cache,
)
from db import get_db
from models.articlemodel import ArticleModel
from models.base import model_to_dict
from query_params import ArticleFilterParams, CommonArticleQueryParams, PaginationParams
from schemas.article import ArticleSchema, ArticleUpdateSchema
from utils import handle_api_key

app = FastAPI(dependencies=[Depends(handle_api_key)])


@app.get("/articles/{article_id}", status_code=status.HTTP_200_OK)
def get_article(
    article_params: Annotated[CommonArticleQueryParams, Depends()],
    db: Session = Depends(get_db),
):
    article_from_cache = get_article_from_cache(article_id=article_params.pk)

    if article_from_cache:
        return article_from_cache

    article = (
        db.query(ArticleModel).filter(ArticleModel.id == article_params.pk).first()
    )

    if not article:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")

    set_article_in_cache(
        article_id=article_params.pk, article_data=model_to_dict(article)
    )
    return article


@app.get("/articles", status_code=status.HTTP_200_OK)
def get_articles(
    article_filters: Annotated[ArticleFilterParams, Depends()],
    pagination_params: Annotated[PaginationParams, Depends()],
    db: Session = Depends(get_db),
):
    filters = []

    query = db.query(ArticleModel)

    if article_filters.author:
        filters.append(ArticleModel.author.icontains(article_filters.author))

    if article_filters.tags:
        tag_filters = [ArticleModel.tags.any(tag) for tag in article_filters.tags]
        filters.append(or_(*tag_filters))

    if filters:
        query = query.filter(or_(*filters))

    return (
        query.order_by(desc(ArticleModel.published_at))
        .offset(pagination_params.skip)
        .limit(pagination_params.limit)
        .all()
    )


@app.post("/articles", status_code=status.HTTP_201_CREATED)
def post_article(article: ArticleSchema, db: Session = Depends(get_db)):
    article = ArticleModel(**article.model_dump())

    db.add(article)
    db.commit()
    db.refresh(article)
    return article


@app.put("/articles/{article_id}", status_code=status.HTTP_200_OK)
def update_article(
    article_params: Annotated[CommonArticleQueryParams, Depends()],
    article: ArticleUpdateSchema,
    db: Session = Depends(get_db),
):
    current_article = (
        db.query(ArticleModel).filter(ArticleModel.id == article_params.pk).first()
    )

    if not current_article:
        raise HTTPException(
            status_code=404, detail=f'Article "{article_params.pk}" not found'
        )

    for key, value in article.model_dump().items():
        if value:
            setattr(current_article, key, value)

    db.commit()
    db.refresh(current_article)
    invalidate_article_in_cache(article_id=article_params.pk)
    return current_article


@app.delete("/articles/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(
    article_params: Annotated[CommonArticleQueryParams, Depends()],
    db: Session = Depends(get_db),
):
    article = (
        db.query(ArticleModel).filter(ArticleModel.id == article_params.pk).first()
    )
    if not article:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")

    db.delete(article)
    db.commit()
    invalidate_article_in_cache(article_id=article_params.pk)
    return None
