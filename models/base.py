from sqlalchemy.inspection import inspect
from sqlalchemy.orm import declarative_base

Base = declarative_base()


def model_to_dict(instance):
    return {
        c.key: getattr(instance, c.key) for c in inspect(instance).mapper.column_attrs
    }
