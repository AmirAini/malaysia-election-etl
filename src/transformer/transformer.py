from .base import BaseTransformer

class SeatResultsTransformer(BaseTransformer):
    required_fields = [
        "election_name",
        "seat",
        "state",
        "date",
        "party",
        "name",
    ]

    def transform(self, data: dict) -> list[dict]:
        cleaned_rows = []
        for row in data["results"]:
            if "election_name" not in row:
                continue

            self.validate_required_fields(row)
            cleaned_rows.append(self._clean(row))

        return cleaned_rows

    def _clean(self, row):
        return {
            "election_name": row["election_name"].strip(),
            "seat": row["seat"].strip(),
            "state": row["state"].strip(),
            "date": row["date"],
            "party": row["party"].strip(),
            "party_uid": self.optional_string(row.get("party_uid")),
            "coalition": self.optional_string(row.get("coalition")),
            "coalition_uid": self.optional_string(row.get("coalition_uid")),
            "candidate_name": row["name"].strip(),
            "majority": int(row.get("majority") or 0),
            "majority_perc": self.optional_float(row.get("majority_perc")),
            "voter_turnout": int(row.get("voter_turnout") or 0),
            "voter_turnout_perc": self.optional_float(row.get("voter_turnout_perc")),
        }
    

class CandidateResultsTransformer(BaseTransformer):
    required_fields = [
        "name",
        "election_name",
        "type",
        "date",
        "seat",
        "state",
        "party",
        "party_uid",
        "votes",
        "result",
    ]

    def transform(self, data: list[dict]) -> list[dict]:
        cleaned = []
        for row in data["results"]:
            # Temporary: skip non-result/error rows
            self.validate_required_fields(row)
            cleaned.append(self._clean(row))

        return cleaned

    def _clean(self, row):
        return {
            "candidate_name": row["name"].strip(),
            "election_name": row["election_name"].strip(),
            "type": row["type"].strip(),
            "date": row["date"],
            "seat": row["seat"].strip(),
            "state": row["state"].strip(),
            "party": row["party"].strip(),
            "party_uid": row["party_uid"].strip(),
            "coalition": self.optional_string(row.get("coalition")),
            "coalition_uid": self.optional_string(row.get("coalition_uid")),
            "votes": int(row["votes"]),
            "votes_perc": self.optional_float(row.get("votes_perc")),
            "result": row["result"].strip(),
        }

class PartyResultsTransformer(BaseTransformer):
    required_fields = [
        "known_as_uid",
        "known_as",
        "party_type",
        "election_name",
        "type",
        "date",
        "state",
        "seats_contested",
        "seats_won",
        "seats_total",
        "votes",
    ]

    def transform(self, data) -> list[dict]:
        rows = data.get("results", data) if isinstance(data, dict) else data
        return [self._clean(row) for row in rows if self.validate_required_fields(row) is None]

    def _clean(self, row: dict) -> dict:
        return {
            "known_as_uid": row["known_as_uid"].strip(),
            "known_as": row["known_as"].strip(),
            "party_type": row["party_type"].strip(),
            "election_name": row["election_name"].strip(),
            "type": row["type"].strip(),
            "date": row["date"],
            "state": row["state"].strip(),
            "coalition": self.optional_string(row.get("coalition")),
            "coalition_uid": self.optional_string(row.get("coalition_uid")),
            "seats_contested": int(row.get("seats_contested") or 0),
            "seats_won": int(row.get("seats_won") or 0),
            "seats_total": int(row.get("seats_total") or 0),
            "seats_contested_perc": self.optional_float(row.get("seats_contested_perc")),
            "seats_won_perc": self.optional_float(row.get("seats_won_perc")),
            "votes": int(row.get("votes") or 0),
            "votes_perc": self.optional_float(row.get("votes_perc")),
        }

class ElectionStatsResultsTransformer(BaseTransformer):
    required_fields = [
        "voters_total",
        "voter_turnout",
        "voter_turnout_perc",
        "votes_rejected",
        "votes_rejected_perc",
        "n_candidates",
    ]

    def transform(self, data) -> list[dict]:
        rows = data.get("stats", [])
        return [self._clean(row) for row in rows if self.validate_required_fields(row) is None]
    

    def _clean(self, row: dict) -> dict:
        return {
            "voters_total": int(row.get("voters_total") or 0),
            "voter_turnout": int(row.get("voter_turnout") or 0),
            "voter_turnout_perc": self.optional_float(row.get("voter_turnout_perc")),
            "votes_rejected": int(row.get("votes_rejected") or 0),
            "votes_rejected_perc": self.optional_float(row.get("votes_rejected_perc")),
            "n_candidates": int(row.get("n_candidates") or 0),
        }


class ElectionSeatResultsTransformer(BaseTransformer):
    required_fields = [
        "seat",
        "state",
        "date",
        "name",
        "party",
        "party_uid",
        "coalition",
        "coalition_uid",
        "n_candidates",
        "voters_total",
        "voter_turnout",
        "majority",
    ]

    def transform(self, data) -> list[dict]:
        rows = data.get("by_seat", [])
        return [self._clean(row) for row in rows if self.validate_required_fields(row) is None]

    def _clean(self, row: dict) -> dict:
        return {
            "seat": row["seat"].strip(),
            "state": row["state"].strip(),
            "date": row["date"],
            "winner_name": row["name"].strip(),
            "party": row["party"].strip(),
            "party_uid": row["party_uid"].strip(),
            "coalition": row["coalition"].strip(),
            "coalition_uid": row.get("coalition_uid"),
            "party_lost": row.get("party_lost") or [],
            "party_lost_uid": row.get("party_lost_uid") or [],
            "coalition_lost": row.get("coalition_lost") or [],
            "coalition_lost_uid": row.get("coalition_lost_uid") or [],
            "n_candidates": int(row.get("n_candidates") or 0),
            "voters_total": int(row.get("voters_total") or 0),
            "voter_turnout": int(row.get("voter_turnout") or 0),
            "voter_turnout_perc": self.optional_float(row.get("voter_turnout_perc")),
            "majority": int(row.get("majority") or 0),
            "majority_perc": self.optional_float(row.get("majority_perc")),
            "votes_rejected": int(row.get("votes_rejected") or 0),
            "votes_rejected_perc": self.optional_float(row.get("votes_rejected_perc")),
        }
    
class ElectionPartyResultsTransformer(BaseTransformer):
    required_fields = [
        "party_uid",
        "party",
        "coalition",
        "coalition_uid",
        "seats_contested",
        "seats_won",
        "seats_total",
        "votes",
        "votes_total",
    ]

    def transform(self, data) -> list[dict]:
        rows = data.get("by_party", [])
        return [self._clean(row) for row in rows if self.validate_required_fields(row) is None]

    def _clean(self, row: dict) -> dict:
        return {
            "party_uid": row["party_uid"].strip(),
            "party": row["party"].strip(),
            "coalition": row["coalition"].strip(),
            "coalition_uid": str(row["coalition_uid"]).strip(),
            "seats_contested": int(row.get("seats_contested") or 0),
            "seats_won": int(row.get("seats_won") or 0),
            "seats_total": int(row.get("seats_total") or 0),
            "seats_contested_perc": self.optional_float(row.get("seats_contested_perc")),
            "seats_won_perc": self.optional_float(row.get("seats_won_perc")),
            "votes": int(row.get("votes") or 0),
            "votes_total": int(row.get("votes_total") or 0),
            "votes_perc": self.optional_float(row.get("votes_perc")),
        }