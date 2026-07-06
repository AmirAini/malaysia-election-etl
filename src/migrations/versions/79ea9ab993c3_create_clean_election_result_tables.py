from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '79ea9ab993c3'
down_revision: Union[str, Sequence[str], None] = "31c4d6c78eb6"
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        "candidate_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("candidate_name", sa.String(255), nullable=False),
        sa.Column("election_name", sa.String(50), nullable=False),
        sa.Column("type", sa.String(50), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("seat", sa.String(255), nullable=False),
        sa.Column("state", sa.String(100), nullable=False),
        sa.Column("party", sa.String(100), nullable=False),
        sa.Column("party_uid", sa.String(50), nullable=False),
        sa.Column("coalition", sa.String(100), nullable=True),
        sa.Column("coalition_uid", sa.String(50), nullable=True),
        sa.Column("votes", sa.Integer(), nullable=False),
        sa.Column("votes_perc", sa.Float(), nullable=True),
        sa.Column("result", sa.String(50), nullable=False),
    )

    op.create_table(
        "party_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("party", sa.String(100), nullable=False),
        sa.Column("party_uid", sa.String(50), nullable=False),
        sa.Column("election_name", sa.String(50), nullable=False),
        sa.Column("type", sa.String(50), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("seat", sa.String(255), nullable=False),
        sa.Column("state", sa.String(100), nullable=False),
        sa.Column("candidate_name", sa.String(255), nullable=False),
        sa.Column("coalition", sa.String(100), nullable=True),
        sa.Column("coalition_uid", sa.String(50), nullable=True),
        sa.Column("votes", sa.Integer(), nullable=False),
        sa.Column("votes_perc", sa.Float(), nullable=True),
        sa.Column("result", sa.String(50), nullable=False),
    )

    op.create_table(
        "election_party_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("party_uid", sa.String(50), nullable=False),
        sa.Column("party", sa.String(100), nullable=False),
        sa.Column("coalition", sa.String(100), nullable=False),
        sa.Column("coalition_uid", sa.String(50), nullable=False),
        sa.Column("seats_contested", sa.Integer(), nullable=False),
        sa.Column("seats_won", sa.Integer(), nullable=False),
        sa.Column("seats_total", sa.Integer(), nullable=False),
        sa.Column("seats_contested_perc", sa.Float(), nullable=True),
        sa.Column("seats_won_perc", sa.Float(), nullable=True),
        sa.Column("votes", sa.Integer(), nullable=False),
        sa.Column("votes_total", sa.Integer(), nullable=False),
        sa.Column("votes_perc", sa.Float(), nullable=True),
    )

    op.create_table(
        "election_seat_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("seat", sa.String(255), nullable=False),
        sa.Column("state", sa.String(100), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("winner_name", sa.String(255), nullable=False),
        sa.Column("party", sa.String(100), nullable=False),
        sa.Column("party_uid", sa.String(50), nullable=False),
        sa.Column("coalition", sa.String(100), nullable=False),
        sa.Column("coalition_uid", sa.Integer(), nullable=False),
        sa.Column("party_lost", postgresql.ARRAY(sa.String()), nullable=True),
        sa.Column("party_lost_uid", postgresql.ARRAY(sa.String()), nullable=True),
        sa.Column("coalition_lost", postgresql.ARRAY(sa.String()), nullable=True),
        sa.Column("coalition_lost_uid", postgresql.ARRAY(sa.Integer()), nullable=True),
        sa.Column("n_candidates", sa.Integer(), nullable=False),
        sa.Column("voters_total", sa.Integer(), nullable=False),
        sa.Column("voter_turnout", sa.Integer(), nullable=False),
        sa.Column("voter_turnout_perc", sa.Float(), nullable=True),
        sa.Column("majority", sa.Integer(), nullable=False),
        sa.Column("majority_perc", sa.Float(), nullable=True),
        sa.Column("votes_rejected", sa.Integer(), nullable=True),
        sa.Column("votes_rejected_perc", sa.Float(), nullable=True),
    )

    op.create_table(
        "election_stats_results",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("voters_total", sa.Integer(), nullable=False),
        sa.Column("voter_turnout", sa.Integer(), nullable=False),
        sa.Column("voter_turnout_perc", sa.Float(), nullable=False),
        sa.Column("votes_rejected", sa.Integer(), nullable=False),
        sa.Column("votes_rejected_perc", sa.Float(), nullable=False),
        sa.Column("n_candidates", sa.Integer(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("election_stats_results")
    op.drop_table("election_seat_results")
    op.drop_table("election_party_results")
    op.drop_table("party_results")
    op.drop_table("candidate_results")