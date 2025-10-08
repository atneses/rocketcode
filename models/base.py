from datetime import datetime
from typing import Dict

from sqlalchemy.inspection import inspect
from sqlalchemy.orm import declarative_base

Base = declarative_base()


def model_to_dict(instance) -> Dict[str, str]:
    result = {}
    for c in inspect(instance).mapper.column_attrs:
        value = getattr(instance, c.key)
        if isinstance(value, datetime):
            value = value.isoformat()
        result[c.key] = value
    return result
