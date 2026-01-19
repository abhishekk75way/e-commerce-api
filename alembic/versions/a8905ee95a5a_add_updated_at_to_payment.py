"""add updated_at to payment

Revision ID: a8905ee95a5a
Revises: 6db7ed75d8f2
Create Date: 2026-01-19 12:59:26.248529

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision: str = 'a8905ee95a5a'
down_revision: Union[str, Sequence[str], None] = '6db7ed75d8f2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "payment",
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.func.now()
        )
    )


def downgrade() -> None:
    op.drop_column("payment", "updated_at")