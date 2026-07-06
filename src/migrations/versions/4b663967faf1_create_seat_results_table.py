"""create seat results table

Revision ID: 4b663967faf1
Revises: 79ea9ab993c3
Create Date: 2026-07-06 13:18:22.492059

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4b663967faf1'
down_revision: Union[str, Sequence[str], None] = '79ea9ab993c3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        "seat_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("election_name", sa.String(50), nullable=False),
        sa.Column("seat", sa.String(255), nullable=False),
        sa.Column("state", sa.String(100), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("party", sa.String(100), nullable=False),
        sa.Column("party_uid", sa.String(50), nullable=True),
        sa.Column("coalition", sa.String(100), nullable=True),
        sa.Column("coalition_uid", sa.String(50), nullable=True),
        sa.Column("candidate_name", sa.String(255), nullable=False),
        sa.Column("majority", sa.Integer(), nullable=True),
        sa.Column("majority_perc", sa.Float(), nullable=True),
        sa.Column("voter_turnout", sa.Integer(), nullable=True),
        sa.Column("voter_turnout_perc", sa.Float(), nullable=True),
    )


def downgrade() -> None:
    op.drop_table("seat_results")