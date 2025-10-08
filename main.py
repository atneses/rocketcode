from typing import List

from fastapi import FastAPI, HTTPException, Query, status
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
from schemas.article import ArticleSchema, ArticleUpdateSchema

app = FastAPI()


@app.get("/articles/{article_id}", status_code=status.HTTP_200_OK)
def get_article(article_id: int, db: Session = Depends(get_db)):
    article_from_cache = get_article_from_cache(article_id=article_id)

    if article_from_cache:
        return article_from_cache

    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()

    if not article:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")

    set_article_in_cache(
        article_id=article_id,
        article_data=ArticleSchema.model_validate(model_to_dict(article)),
    )
    return article


@app.get("/articles", status_code=status.HTTP_200_OK)
def get_articles(
    author: str = None,
    tags: List[str] = Query(default=None),
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    filters = []

    query = db.query(ArticleModel)

    if author:
        filters.append(ArticleModel.author.icontains(author))

    if tags:
        tag_filters = [ArticleModel.tags.any(tag) for tag in tags]
        filters.append(or_(*tag_filters))

    if filters:
        query = query.filter(or_(*filters))

    return (
        query.order_by(desc(ArticleModel.published_at)).offset(skip).limit(limit).all()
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
    article_id: int,
    article: ArticleUpdateSchema,
    db: Session = Depends(get_db),
):
    current_article = (
        db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    )

    if not current_article:
        raise HTTPException(status_code=404, detail=f'Article "{article_id}" not found')

    for key, value in article.model_dump().items():
        if value:
            setattr(current_article, key, value)

    db.commit()
    db.refresh(current_article)
    invalidate_article_in_cache(article_id=article_id)
    return current_article


@app.delete("/articles/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(article_id: int, db: Session = Depends(get_db)):
    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")

    db.delete(article)
    db.commit()
    invalidate_article_in_cache(article_id=article_id)
    return None
