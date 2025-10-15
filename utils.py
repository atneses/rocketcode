from datetime import datetime

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader


def serialize_date_time(obj) -> str:
    if isinstance(obj, datetime):
        return obj.isoformat()
    return str(obj)


api_key = APIKeyHeader(name="x-api-key")


def handle_api_key(key: str = Security(api_key)) -> bool:
    valid_key = "valid_key"

    if not key == valid_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid API key",
        )
