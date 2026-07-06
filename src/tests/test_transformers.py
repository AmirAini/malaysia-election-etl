import pytest

from transformer.base import BaseTransformer
from transformer.transformer import (
    CandidateResultsTransformer,
    PartyResultsTransformer,
    SeatResultsTransformer,
)


def test_seat_results_transformer_cleans_row():
    data = {
        "results": [
            {
                "election_name": "GE-15",
                "seat": "P.001 Padang Besar",
                "state": "Perlis",
                "date": "2022-11-19",
                "party": "PAS",
                "party_uid": "004-PAS",
                "coalition": "PN",
                "coalition_uid": "011-PN",
                "name": "Rushdan bin Rusmi",
                "majority": 12514,
                "majority_perc": 27.63,
                "voter_turnout": 45000,
                "voter_turnout_perc": 78.5,
            }
        ]
    }

    rows = SeatResultsTransformer().transform(data)

    assert rows == [
        {
            "election_name": "GE-15",
            "seat": "P.001 Padang Besar",
            "state": "Perlis",
            "date": "2022-11-19",
            "party": "PAS",
            "party_uid": "004-PAS",
            "coalition": "PN",
            "coalition_uid": "011-PN",
            "candidate_name": "Rushdan bin Rusmi",
            "majority": 12514,
            "majority_perc": 27.63,
            "voter_turnout": 45000,
            "voter_turnout_perc": 78.5,
        }
    ]


def test_seat_results_transformer_skips_rows_without_election_name():
    data = {"results": [{"foo": "bar"}]}

    assert SeatResultsTransformer().transform(data) == []


def test_candidate_results_transformer_cleans_row():
    data = {
        "results": [
            {
                "name": "Lim Kit Siang",
                "election_name": "GE-14",
                "type": "parlimen",
                "date": "2018-05-09",
                "seat": "P.162 Iskandar Puteri",
                "state": "Johor",
                "party": "DAP",
                "party_uid": "021-DAP",
                "coalition": "PH",
                "coalition_uid": "007-PH",
                "votes": 80726,
                "votes_perc": 69.24,
                "result": "WON",
            }
        ]
    }

    rows = CandidateResultsTransformer().transform(data)

    assert rows[0]["candidate_name"] == "Lim Kit Siang"
    assert rows[0]["votes"] == 80726
    assert rows[0]["party_uid"] == "021-DAP"


def test_party_results_transformer_cleans_row():
    """Regression test for the party-results API mismatch fixed this session:
    the real /parties/results payload is a per-election summary, not per-candidate rows."""
    data = {
        "results": [
            {
                "party_type": "party",
                "state": "Malaysia",
                "type": "parlimen",
                "known_as_uid": "046-AMANAH",
                "known_as": "AMANAH",
                "coalition": "PH",
                "coalition_uid": "007-PH",
                "election_name": "GE-15",
                "date": "2022-11-19",
                "seats_contested": 54,
                "seats_won": 8,
                "seats_total": 222,
                "seats_contested_perc": 24.32,
                "seats_won_perc": 3.6,
                "votes": 884391,
                "votes_perc": 5.66,
            }
        ]
    }

    rows = PartyResultsTransformer().transform(data)

    assert rows == [
        {
            "known_as_uid": "046-AMANAH",
            "known_as": "AMANAH",
            "party_type": "party",
            "election_name": "GE-15",
            "type": "parlimen",
            "date": "2022-11-19",
            "state": "Malaysia",
            "coalition": "PH",
            "coalition_uid": "007-PH",
            "seats_contested": 54,
            "seats_won": 8,
            "seats_total": 222,
            "seats_contested_perc": 24.32,
            "seats_won_perc": 3.6,
            "votes": 884391,
            "votes_perc": 5.66,
        }
    ]


def test_party_results_transformer_missing_required_field_raises():
    data = {"results": [{"party_type": "party"}]}

    with pytest.raises(ValueError):
        PartyResultsTransformer().transform(data)


@pytest.mark.parametrize("value", [None, ""])
def test_optional_string_blank_is_none(value):
    assert BaseTransformer.optional_string(value) is None


def test_optional_string_strips_whitespace():
    assert BaseTransformer.optional_string("  PH  ") == "PH"


@pytest.mark.parametrize("value", [None, ""])
def test_optional_float_blank_is_none(value):
    assert BaseTransformer.optional_float(value) is None


def test_optional_float_converts():
    assert BaseTransformer.optional_float("12.5") == 12.5
