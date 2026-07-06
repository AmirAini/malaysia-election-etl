import pytest

from jobs.factory import JobFactory
from jobs.jobs import PartyResultsJob, SeatResultsJob
from repository.repository import PartyResultsRepository, SeatResultsRepository
from transformer.transformer import PartyResultsTransformer, SeatResultsTransformer


def _create(class_name, **overrides):
    kwargs = {
        "engine": None,
        "slug": None,
        "uid": None,
        "party_type": None,
        "state": None,
        "election": None,
        "election_type": None,
    }
    kwargs.update(overrides)
    return JobFactory.create(class_name=class_name, **kwargs)


def test_seat_results_wiring_only_forwards_slug():
    job = _create("seat-results", slug="p001-padang-besar-perlis")

    assert isinstance(job, SeatResultsJob)
    assert isinstance(job.transformer, SeatResultsTransformer)
    assert isinstance(job.repository, SeatResultsRepository)
    assert job.slug == "p001-padang-besar-perlis"


def test_party_results_wiring_forwards_all_four_params():
    job = _create(
        "party-results",
        uid="046-AMANAH",
        party_type="coalition",
        state="Kedah",
        election_type="parlimen",
    )

    assert isinstance(job, PartyResultsJob)
    assert isinstance(job.transformer, PartyResultsTransformer)
    assert isinstance(job.repository, PartyResultsRepository)
    assert job.uid == "046-AMANAH"
    assert job.party_type == "coalition"
    assert job.state == "Kedah"
    assert job.election_type == "parlimen"


def test_unknown_job_name_raises():
    with pytest.raises(ValueError):
        _create("not-a-real-job")
