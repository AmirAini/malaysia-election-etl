"""change election seat coalition lost uid to string array

Revision ID: 6df3dacb5b31
Revises: d5d36428e790
Create Date: 2026-07-06 15:21:00.031490

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '6df3dacb5b31'
down_revision: Union[str, Sequence[str], None] = 'd5d36428e790'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "election_seat_results",
        "coalition_lost_uid",
        existing_type=postgresql.ARRAY(sa.Integer()),
        type_=postgresql.ARRAY(sa.String()),
        existing_nullable=True,
    )


def downgrade() -> None:
    op.alter_column(
        "election_seat_results",
        "coalition_lost_uid",
        existing_type=postgresql.ARRAY(sa.String()),
        type_=postgresql.ARRAY(sa.Integer()),
        existing_nullable=True,
    )