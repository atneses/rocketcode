"""init model

Revision ID: 2b4170df8b00
Revises:
Create Date: 2025-10-07 19:00:12.452243+00:00

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "2b4170df8b00"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


ARTICLES_TABLE_NAME = "articles"


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        ARTICLES_TABLE_NAME,
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("title", sa.String(length=255), nullable=False, unique=True),
        sa.Column("body", sa.Text, nullable=False),
        sa.Column("tags", sa.ARRAY(sa.String), nullable=True),
        sa.Column("author", sa.String(length=100), nullable=False, unique=True),
        sa.Column(
            "published_at", sa.DateTime, server_default=sa.func.now(), nullable=False
        ),
        sa.Column(
            "created_at", sa.DateTime, server_default=sa.func.now(), nullable=False
        ),
        sa.Column(
            "updated_at",
            sa.DateTime,
            server_default=sa.func.now(),
            onupdate=sa.func.now(),
            nullable=False,
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table(ARTICLES_TABLE_NAME)
