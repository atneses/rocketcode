from fastapi import FastAPI, HTTPException
from fastapi.params import Depends
from sqlalchemy.orm import Session
from fastapi import status
from models.articlemodel import ArticleModel
from schemas.article import ArticleSchema
from db import get_db

app = FastAPI()


@app.get("/articles/{article_id}")
def get_articles(article_id: int, db: Session = Depends(get_db)):
    article = db.query(ArticleModel).filter(ArticleModel.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    return article


@app.post("/articles}", status_code=status.HTTP_201_CREATED)
def post_article(article: ArticleSchema, db: Session = Depends(get_db)):
    article = ArticleModel(**article.model_dump())

    db.add(article)
    db.commit()
    db.refresh(article)
    return article
