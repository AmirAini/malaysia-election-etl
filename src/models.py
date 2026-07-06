"""
Canonical schema definitions.

This is the single source of truth for table shape: Alembic's env.py diffs
the live DB against this metadata (via `alembic revision --autogenerate`),
and repositories build their INSERT/DELETE statements from these Table
objects instead of hand-typed SQL. Changing a column means updating both a
migration and the matching Table below.
"""

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    Float,
    Integer,
    MetaData,
    String,
    Table,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import ARRAY, JSONB

metadata = MetaData()

raw_election_data = Table(
    "raw_election_data",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("source", String(100), nullable=False),
    Column("endpoint", Text, nullable=False),
    Column("state", String(100)),
    Column("payload", JSONB, nullable=False),
    Column("fetched_at", DateTime, server_default=func.now()),
    Column("processed_at", DateTime),
    Column("status", String(50), server_default="pending"),
)

seat_results = Table(
    "seat_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("election_name", String(50), nullable=False),
    Column("seat", String(255), nullable=False),
    Column("state", String(100), nullable=False),
    Column("date", Date, nullable=False),
    Column("party", String(100), nullable=False),
    Column("party_uid", String(50)),
    Column("coalition", String(100)),
    Column("coalition_uid", String(50)),
    Column("candidate_name", String(255), nullable=False),
    Column("majority", Integer),
    Column("majority_perc", Float),
    Column("voter_turnout", Integer),
    Column("voter_turnout_perc", Float),
    Column("slug", String(255)),
)

candidate_results = Table(
    "candidate_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("candidate_name", String(255), nullable=False),
    Column("election_name", String(50), nullable=False),
    Column("type", String(50), nullable=False),
    Column("date", Date, nullable=False),
    Column("seat", String(255), nullable=False),
    Column("state", String(100), nullable=False),
    Column("party", String(100), nullable=False),
    Column("party_uid", String(50), nullable=False),
    Column("coalition", String(100)),
    Column("coalition_uid", String(50)),
    Column("votes", Integer, nullable=False),
    Column("votes_perc", Float),
    Column("result", String(50), nullable=False),
    Column("candidate_uid", String(50)),
)

party_results = Table(
    "party_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("party", String(100), nullable=False),
    Column("party_uid", String(50), nullable=False),
    Column("election_name", String(50), nullable=False),
    Column("type", String(50), nullable=False),
    Column("date", Date, nullable=False),
    Column("state", String(100), nullable=False),
    Column("coalition", String(100)),
    Column("coalition_uid", String(50)),
    Column("votes", Integer, nullable=False),
    Column("votes_perc", Float),
    Column("known_as_uid", String(50)),
    Column("party_type", String(20)),
    Column("seats_contested", Integer),
    Column("seats_won", Integer),
    Column("seats_total", Integer),
    Column("seats_contested_perc", Float),
    Column("seats_won_perc", Float),
)

election_party_results = Table(
    "election_party_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("party_uid", String(50), nullable=False),
    Column("party", String(100), nullable=False),
    Column("coalition", String(100), nullable=False),
    Column("coalition_uid", String(50), nullable=False),
    Column("seats_contested", Integer, nullable=False),
    Column("seats_won", Integer, nullable=False),
    Column("seats_total", Integer, nullable=False),
    Column("seats_contested_perc", Float),
    Column("seats_won_perc", Float),
    Column("votes", Integer, nullable=False),
    Column("votes_total", Integer, nullable=False),
    Column("votes_perc", Float),
    Column("state", String(100)),
    Column("election_name", String(50)),
)

election_seat_results = Table(
    "election_seat_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("seat", String(255), nullable=False),
    Column("state", String(100), nullable=False),
    Column("date", Date, nullable=False),
    Column("winner_name", String(255), nullable=False),
    Column("party", String(100), nullable=False),
    Column("party_uid", String(50), nullable=False),
    Column("coalition", String(100), nullable=False),
    Column("coalition_uid", String(50), nullable=False),
    Column("party_lost", ARRAY(String)),
    Column("party_lost_uid", ARRAY(String)),
    Column("coalition_lost", ARRAY(String)),
    Column("coalition_lost_uid", ARRAY(String)),
    Column("n_candidates", Integer, nullable=False),
    Column("voters_total", Integer, nullable=False),
    Column("voter_turnout", Integer, nullable=False),
    Column("voter_turnout_perc", Float),
    Column("majority", Integer, nullable=False),
    Column("majority_perc", Float),
    Column("votes_rejected", Integer),
    Column("votes_rejected_perc", Float),
    Column("election_scope", String(100)),
    Column("election_name", String(50)),
)

election_stats_results = Table(
    "election_stats_results",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("voters_total", Integer, nullable=False),
    Column("voter_turnout", Integer, nullable=False),
    Column("voter_turnout_perc", Float, nullable=False),
    Column("votes_rejected", Integer, nullable=False),
    Column("votes_rejected_perc", Float, nullable=False),
    Column("n_candidates", Integer, nullable=False),
    Column("state", String(100)),
    Column("election_name", String(50)),
)
