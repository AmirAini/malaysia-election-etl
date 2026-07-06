"""rework party results schema for parties results api

Revision ID: db3a77aea39f
Revises: 05260fa66e29
Create Date: 2026-07-06 16:31:35.199585

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'db3a77aea39f'
down_revision: Union[str, Sequence[str], None] = '05260fa66e29'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema.

    party_results was modeled around per-candidate rows, but the live
    /parties/results endpoint actually returns per-election party/coalition
    summaries (known_as_uid, seats_contested, seats_won, ...). seat,
    candidate_name and result never matched that shape; the remaining
    columns (party, party_uid, election_name, type, date, state, coalition,
    coalition_uid, votes, votes_perc) are reused as-is.
    """
    op.drop_column("party_results", "seat")
    op.drop_column("party_results", "candidate_name")
    op.drop_column("party_results", "result")

    op.add_column("party_results", sa.Column("known_as_uid", sa.String(50), nullable=True))
    op.add_column("party_results", sa.Column("party_type", sa.String(20), nullable=True))
    op.add_column("party_results", sa.Column("seats_contested", sa.Integer(), nullable=True))
    op.add_column("party_results", sa.Column("seats_won", sa.Integer(), nullable=True))
    op.add_column("party_results", sa.Column("seats_total", sa.Integer(), nullable=True))
    op.add_column("party_results", sa.Column("seats_contested_perc", sa.Float(), nullable=True))
    op.add_column("party_results", sa.Column("seats_won_perc", sa.Float(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("party_results", "seats_won_perc")
    op.drop_column("party_results", "seats_contested_perc")
    op.drop_column("party_results", "seats_total")
    op.drop_column("party_results", "seats_won")
    op.drop_column("party_results", "seats_contested")
    op.drop_column("party_results", "party_type")
    op.drop_column("party_results", "known_as_uid")

    op.add_column("party_results", sa.Column("result", sa.String(50), nullable=True))
    op.add_column("party_results", sa.Column("candidate_name", sa.String(255), nullable=True))
    op.add_column("party_results", sa.Column("seat", sa.String(255), nullable=True))
