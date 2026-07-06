"""change election seat coalition uid to string

Revision ID: d5d36428e790
Revises: 4b663967faf1
Create Date: 2026-07-06 15:18:28.038294

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd5d36428e790'
down_revision: Union[str, Sequence[str], None] = '4b663967faf1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.alter_column(
        "election_seat_results",
        "coalition_uid",
        existing_type=sa.Integer(),
        type_=sa.String(50),
        existing_nullable=True,
    )


def downgrade() -> None:
    op.alter_column(
        "election_seat_results",
        "coalition_uid",
        existing_type=sa.String(50),
        type_=sa.Integer(),
        existing_nullable=True,
    )
