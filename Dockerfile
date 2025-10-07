FROM python:3.13

RUN apt-get update

COPY . /app

WORKDIR /app

RUN pip install -r requirements.txt

RUN pre-commit install --install-hooks
