"""add stable dedup identifier columns

Revision ID: 05260fa66e29
Revises: 6df3dacb5b31
Create Date: 2026-07-06 16:31:31.780409

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '05260fa66e29'
down_revision: Union[str, Sequence[str], None] = '6df3dacb5b31'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("seat_results", sa.Column("slug", sa.String(255), nullable=True))
    op.add_column("candidate_results", sa.Column("candidate_uid", sa.String(50), nullable=True))

    op.add_column("election_party_results", sa.Column("state", sa.String(100), nullable=True))
    op.add_column("election_party_results", sa.Column("election_name", sa.String(50), nullable=True))

    op.add_column("election_seat_results", sa.Column("election_scope", sa.String(100), nullable=True))
    op.add_column("election_seat_results", sa.Column("election_name", sa.String(50), nullable=True))

    op.add_column("election_stats_results", sa.Column("state", sa.String(100), nullable=True))
    op.add_column("election_stats_results", sa.Column("election_name", sa.String(50), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("election_stats_results", "election_name")
    op.drop_column("election_stats_results", "state")

    op.drop_column("election_seat_results", "election_name")
    op.drop_column("election_seat_results", "election_scope")

    op.drop_column("election_party_results", "election_name")
    op.drop_column("election_party_results", "state")

    op.drop_column("candidate_results", "candidate_uid")
    op.drop_column("seat_results", "slug")
