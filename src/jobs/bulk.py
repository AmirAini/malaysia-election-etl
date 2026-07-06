from jobs.factory import JobFactory
from jobs.orchestrator import JobHandler


class BulkSyncHandler:
    """
    Discovers entities via the API's dropdown/list endpoints and runs the
    existing per-entity job/JobHandler for each one. Never transforms or
    saves data itself.
    """

    def __init__(self, extractor, engine, raw_repository):
        self.extractor = extractor
        self.engine = engine
        self.raw_repository = raw_repository

    def sync_all_seats(self) -> None:
        seats = self.extractor.fetch("/seats/dropdown")["seats"]
        total = len(seats)
        succeeded = failed = 0

        for i, seat in enumerate(seats, start=1):
            slug = seat["slug"]
            print(f"[{i}/{total}] Syncing seat {slug}")
            try:
                self._run_job("seat-results", slug=slug)
                succeeded += 1
            except Exception as e:
                print(f"Failed syncing seat {slug}: {e}")
                failed += 1

        print(f"Seats sync complete: {succeeded} succeeded, {failed} failed, {total} total")

    def sync_all_candidates(self) -> None:
        candidates = self.extractor.fetch("/candidates/dropdown")["candidates"]
        total = len(candidates)
        succeeded = failed = 0

        for i, candidate in enumerate(candidates, start=1):
            uid = candidate["uid"]
            print(f"[{i}/{total}] Syncing candidate {uid}")
            try:
                self._run_job("candidate-results", uid=uid)
                succeeded += 1
            except Exception as e:
                print(f"Failed syncing candidate {uid}: {e}")
                failed += 1

        print(f"Candidates sync complete: {succeeded} succeeded, {failed} failed, {total} total")

    def sync_all_parties(self) -> None:
        parties = self.extractor.fetch("/parties/dropdown")["data"]
        total = len(parties)
        succeeded = failed = 0

        for i, party in enumerate(parties, start=1):
            uid = party["uid"]
            party_type = party["type"]
            print(f"[{i}/{total}] Syncing {party_type} {uid}")
            try:
                self._run_job("party-results", uid=uid, party_type=party_type)
                succeeded += 1
            except Exception as e:
                print(f"Failed syncing {party_type} {uid}: {e}")
                failed += 1

        print(f"Parties sync complete: {succeeded} succeeded, {failed} failed, {total} total")

    def sync_all_elections(self) -> None:
        elections = self.extractor.fetch("/elections/dropdown")["elections"]
        job_names = ("election-party", "election-seat", "election-stats")
        total = len(elections) * len(job_names)
        succeeded = failed = 0
        i = 0

        for election in elections:
            state = election["state"]
            election_name = election["election"]
            for job_name in job_names:
                i += 1
                print(f"[{i}/{total}] Syncing {job_name} {state}/{election_name}")
                try:
                    self._run_job(job_name, state=state, election=election_name)
                    succeeded += 1
                except Exception as e:
                    print(f"Failed syncing {job_name} {state}/{election_name}: {e}")
                    failed += 1

        print(f"Elections sync complete: {succeeded} succeeded, {failed} failed, {total} total")

    def sync_all(self) -> None:
        self.sync_all_seats()
        self.sync_all_candidates()
        self.sync_all_parties()
        self.sync_all_elections()

    def _run_job(self, job_name, slug=None, uid=None, party_type=None, state=None, election=None):
        job = JobFactory.create(
            class_name=job_name,
            engine=self.engine,
            slug=slug,
            uid=uid,
            party_type=party_type,
            state=state,
            election=election,
            election_type=None,
        )
        JobHandler(
            extractor=self.extractor,
            raw_repository=self.raw_repository,
            job=job,
        ).handle()
