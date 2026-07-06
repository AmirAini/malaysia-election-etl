from sqlalchemy import delete, insert

from models import (
    candidate_results,
    election_party_results,
    election_seat_results,
    election_stats_results,
    party_results,
    seat_results,
)


class SeatResultsRepository:
    """
    Repository responsible for persisting transformed seat results.
    """

    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, seat_results_rows: list[dict], context: dict | None = None) -> None:
        """
        Saves all transformed seat results to the database.
        """

        if not seat_results_rows:
            return

        context = context or {}
        slug = context.get("slug")
        rows = [{**row, "slug": slug} for row in seat_results_rows]

        with self.engine.begin() as conn:
            conn.execute(delete(seat_results).where(seat_results.c.slug == slug))
            conn.execute(insert(seat_results), rows)

class CandidateResultsRepository:
    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, rows: list[dict], context: dict | None = None) -> None:
        if not rows:
            return

        context = context or {}
        candidate_uid = context.get("uid")
        enriched = [{**row, "candidate_uid": candidate_uid} for row in rows]

        with self.engine.begin() as conn:
            conn.execute(delete(candidate_results).where(candidate_results.c.candidate_uid == candidate_uid))
            conn.execute(insert(candidate_results), enriched)

class PartyResultsRepository:
    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, rows: list[dict], context: dict | None = None) -> None:
        if not rows:
            return

        context = context or {}
        party_uid = context.get("uid")
        enriched = [
            {**row, "party_uid": party_uid, "party": row["known_as"]}
            for row in rows
        ]

        with self.engine.begin() as conn:
            conn.execute(delete(party_results).where(party_results.c.party_uid == party_uid))
            conn.execute(insert(party_results), enriched)

class ElectionPartyResultsRepository:
    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, rows: list[dict], context: dict | None = None) -> None:
        if not rows:
            return

        context = context or {}
        state = context.get("state")
        election_name = context.get("election")
        enriched = [{**row, "state": state, "election_name": election_name} for row in rows]

        with self.engine.begin() as conn:
            conn.execute(
                delete(election_party_results).where(
                    election_party_results.c.state == state,
                    election_party_results.c.election_name == election_name,
                )
            )
            conn.execute(insert(election_party_results), enriched)

class ElectionSeatResultsRepository:
    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, rows: list[dict], context: dict | None = None) -> None:
        if not rows:
            return

        context = context or {}
        election_scope = context.get("state")
        election_name = context.get("election")
        enriched = [
            {**row, "election_scope": election_scope, "election_name": election_name}
            for row in rows
        ]

        with self.engine.begin() as conn:
            conn.execute(
                delete(election_seat_results).where(
                    election_seat_results.c.election_scope == election_scope,
                    election_seat_results.c.election_name == election_name,
                )
            )
            conn.execute(insert(election_seat_results), enriched)

class ElectionStatsResultsRepository:
    def __init__(self, engine):
        self.engine = engine

    def bulk_insert(self, rows: list[dict], context: dict | None = None) -> None:
        if not rows:
            return

        context = context or {}
        state = context.get("state")
        election_name = context.get("election")
        enriched = [{**row, "state": state, "election_name": election_name} for row in rows]

        with self.engine.begin() as conn:
            conn.execute(
                delete(election_stats_results).where(
                    election_stats_results.c.state == state,
                    election_stats_results.c.election_name == election_name,
                )
            )
            conn.execute(insert(election_stats_results), enriched)
