

from jobs.template import BaseApiJob


class SeatResultsJob(BaseApiJob):
    endpoint = "/seats/results"

    def __init__(self, transformer, repository, slug):
        super().__init__(transformer,repository)
        self.slug = slug


    def params(self):
        return {
            "slug": self.slug,
            "lineage": "true",
        }

class CandidateResultsJob(BaseApiJob):
    endpoint = "/candidates"

    def __init__(self, transformer, repository, uid):
        super().__init__(transformer,repository)
        self.uid = uid


    def params(self):
        return {
            "uid": self.uid,
        }


class PartyResultsJob(BaseApiJob):
    endpoint = "/parties/results"

    def __init__(self, transformer, repository, uid, party_type=None, state=None, election_type=None):
        super().__init__(transformer,repository)
        self.uid = uid
        self.party_type = party_type or "party"
        self.state = state or "Malaysia"
        self.election_type = election_type or "parlimen"

    def params(self):
        return {
            "uid": self.uid,
            "type": self.party_type,
            "state": self.state,
            "election_type": self.election_type,
        }

class ElectionByPartyJob(BaseApiJob):
    endpoint = "/elections/by_party"

    def __init__(self, transformer, repository,state: str, election: str):
        super().__init__(transformer, repository)
        self.state = state
        self.election = election

    def params(self) -> dict:
        return {
            "state": self.state,
            "election": self.election,
        }

class ElectionBySeatJob(BaseApiJob):
    endpoint = "/elections/by_seat"

    def __init__(self, transformer, repository,state: str, election: str):
        super().__init__(transformer, repository)
        self.state = state
        self.election = election

    def params(self) -> dict:
        return {
            "state": self.state,
            "election": self.election,
        }

class ElectionStatsJob(BaseApiJob):
    endpoint = "/elections/stats"

    def __init__(self, transformer, repository, state, election):
        super().__init__(transformer, repository)
        self.state = state
        self.election = election

    def params(self) -> dict:
        return {
            "state": self.state,
            "election": self.election,
        }