

from jobs.jobs import (
    CandidateResultsJob, 
    ElectionByPartyJob, 
    ElectionBySeatJob, 
    ElectionStatsJob, 
    PartyResultsJob, 
    SeatResultsJob,
)
from repository.repository import (
    CandidateResultsRepository,
    ElectionPartyResultsRepository,
    ElectionSeatResultsRepository,
    ElectionStatsResultsRepository,
    PartyResultsRepository,
    SeatResultsRepository,
)
from transformer.transformer import (
    CandidateResultsTransformer,
    ElectionPartyResultsTransformer,
    ElectionSeatResultsTransformer,
    ElectionStatsResultsTransformer,
    PartyResultsTransformer, 
    SeatResultsTransformer,
)

class JobFactory:
    _jobs = {
        "seat-results": {
            "job": SeatResultsJob,
            "transformer": SeatResultsTransformer,
            "repository": SeatResultsRepository,
            "params": ["slug"],
        },
        "candidate-results": {
            "job": CandidateResultsJob,
            "transformer": CandidateResultsTransformer,
            "repository": CandidateResultsRepository,
            "params": ["uid"],
        },
        "party-results": {
            "job": PartyResultsJob,
            "transformer": PartyResultsTransformer,
            "repository": PartyResultsRepository,
            "params": ["uid", "party_type", "state", "election_type"],
        },
        "election-party": {
            "job": ElectionByPartyJob,
            "transformer": ElectionPartyResultsTransformer,
            "repository": ElectionPartyResultsRepository,
            "params": ["state", "election"],
        },
        "election-seat": {
            "job": ElectionBySeatJob,
            "transformer": ElectionSeatResultsTransformer,
            "repository": ElectionSeatResultsRepository,
            "params": ["state", "election"],
        },
        "election-stats": {
            "job": ElectionStatsJob,
            "transformer": ElectionStatsResultsTransformer,
            "repository": ElectionStatsResultsRepository,
            "params": ["state", "election"],
        },
    }

    @classmethod
    def create(cls, class_name, **kwargs):
        config = cls._jobs.get(class_name)
        engine = kwargs.pop("engine")

        if config is None:
            raise ValueError(f"Name given: {class_name} is not allowed.")
        
        # instantiate (depandency injection)
        transformer = config.get("transformer")()
        repository = config.get("repository")(engine)
        
        # only pick kwargs needed for the job
        job_kwargs = {key:kwargs[key] for key in config.get("params") }

        # returns instatntiated class
        return config.get('job')(transformer,repository, **job_kwargs)