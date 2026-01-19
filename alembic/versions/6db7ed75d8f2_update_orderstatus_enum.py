"""update orderstatus enum

Revision ID: 6db7ed75d8f2
Revises: 92fc63f1db59
Create Date: 2026-01-19 12:54:29.819684
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision: str = "6db7ed75d8f2"
down_revision: Union[str, Sequence[str], None] = "92fc63f1db59"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Detach column from enum
    op.execute(
        """
        ALTER TABLE "order"
        ALTER COLUMN status TYPE TEXT;
        """
    )

    # 2. Drop old enum
    op.execute(
        """
        DROP TYPE IF EXISTS orderstatus;
        """
    )

    # 3. Recreate enum (MUST MATCH PYTHON EXACTLY)
    op.execute(
        """
        CREATE TYPE orderstatus AS ENUM (
            'pending',
            'paid',
            'shipped',
            'delivered',
            'cancelled'
        );
        """
    )

    # 4. Reattach enum to column
    op.execute(
        """
        ALTER TABLE "order"
        ALTER COLUMN status TYPE orderstatus
        USING status::orderstatus;
        """
    )


def downgrade() -> None:
    # Enum downgrades are intentionally skipped
    pass
