from abc import ABC, abstractmethod

import redis

DEFAULT_TTL = 60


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
    def __init__(self, host: str = "redis", port: int = 6379, db: int = 0):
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
