from datetime import datetime


def serialize_date_time(obj) -> str:
    if isinstance(obj, datetime):
        return obj.isoformat()
    return str(obj)
