FROM python:3.13

RUN apt-get update && apt-get install -y postgresql-client

COPY . /app

WORKDIR /app

RUN pip install -r requirements.txt
