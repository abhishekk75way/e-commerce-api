"""add role to user

Revision ID: e92c85079cd2
Revises: a8905ee95a5a
Create Date: 2026-01-19 16:23:51.880360

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel

# revision identifiers, used by Alembic.
revision: str = 'e92c85079cd2'
down_revision: Union[str, Sequence[str], None] = 'a8905ee95a5a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Order indexes
    op.create_index(op.f('ix_order_status'), 'order', ['status'], unique=False)
    op.create_index(op.f('ix_order_user_id'), 'order', ['user_id'], unique=False)

    # ✅ Create enum first
    payment_status_enum = sa.Enum(
        'initiated', 'success', 'failed', 'refunded',
        name='paymentstatus'
    )
    payment_status_enum.create(op.get_bind(), checkfirst=True)

    # ✅ Explicit cast
    op.execute(
        "ALTER TABLE payment "
        "ALTER COLUMN status "
        "TYPE paymentstatus "
        "USING status::paymentstatus"
    )

    op.create_index(op.f('ix_payment_status'), 'payment', ['status'], unique=False)

    # ✅ Add role safely
    op.add_column(
        'user',
        sa.Column('role', sa.String(), server_default='user', nullable=False)
    )


def downgrade() -> None:
    op.drop_column('user', 'role')

    op.drop_index(op.f('ix_payment_status'), table_name='payment')

    op.execute(
        "ALTER TABLE payment "
        "ALTER COLUMN status "
        "TYPE VARCHAR "
        "USING status::text"
    )

    sa.Enum(
        'initiated', 'success', 'failed', 'refunded',
        name='paymentstatus'
    ).drop(op.get_bind(), checkfirst=True)

    op.drop_index(op.f('ix_order_user_id'), table_name='order')
    op.drop_index(op.f('ix_order_status'), table_name='order')
