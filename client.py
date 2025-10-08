import os
from abc import ABC, abstractmethod

import redis
from dotenv import load_dotenv

load_dotenv()

DEFAULT_TTL = 60
REDIS_HOST = os.getenv("REDIS_HOST", default="redis")
REDIS_PORT = os.getenv("REDIS_PORT", default="6379")
REDIS_DB = os.getenv("REDIS_DB", default="0")


class AbstractClient(ABC):
    @abstractmethod
    def get(self, key: int) -> str | None:
        pass

    @abstractmethod
    def set(self, key: int, value: str, ex: int = DEFAULT_TTL) -> None:
        pass

    @abstractmethod
    def invalidate(self, key: int) -> None:
        pass


class Client(AbstractClient):
    def __init__(
        self,
        host: str = REDIS_HOST,
        port: int = REDIS_PORT,
        db: int = REDIS_DB,
    ):
        self.client = redis.Redis(host=host, port=port, db=db)

    def get(self, key: int) -> str | None:
        value = self.client.get(str(key))

        if value is not None:
            return value.decode("utf-8")

        return None

    def set(self, key: int, value: str, ex: int = DEFAULT_TTL) -> None:
        self.client.set(name=str(key), value=value, ex=ex)

    def invalidate(self, key: int) -> None:
        self.client.delete(str(key))
