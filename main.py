from fastapi import FastAPI
from fastapi.params import Depends
from sqlalchemy.orm import Session

from models.articlemodel import ArticleModel
from schemas.article import ArticleSchema
from db import get_db

app = FastAPI()


@app.get("/")
def get_articles():
    return {"message": "Hello World"}


@app.post("/articles}")
def post_article(article: ArticleSchema, db: Session = Depends(get_db)):
    article = ArticleModel(**article.model_dump())

    db.add(article)
    db.commit()
    db.refresh(article)
    return article
