import argparse

from jobs.bulk import BulkSyncHandler
from jobs.factory import JobFactory
from jobs.orchestrator import JobHandler, RawElectionRepository
from extractors.election import ApiExtractor
from config import settings
from db import engine

BULK_JOBS = {
    "sync-all-seats": "sync_all_seats",
    "sync-all-candidates": "sync_all_candidates",
    "sync-all-parties": "sync_all_parties",
    "sync-all-elections": "sync_all_elections",
    "sync-all": "sync_all",
}

def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("job")
    parser.add_argument("--slug")
    parser.add_argument("--uid")
    parser.add_argument("--state")
    parser.add_argument("--election")
    parser.add_argument("--type", dest="party_type")
    parser.add_argument("--election-type", dest="election_type")

    return parser.parse_args()

def main() -> None:
    """
    Starts the program / workflow
    """
    args = get_args()
    extractor = ApiExtractor(
        token=settings.ELECTION_API_TOKEN,
        base_url=settings.ELECTION_API_BASE_URL,
    )
    # saves raw json
    raw_repository = RawElectionRepository(engine)

    if args.job in BULK_JOBS:
        bulk_handler = BulkSyncHandler(extractor=extractor, engine=engine, raw_repository=raw_repository)
        getattr(bulk_handler, BULK_JOBS[args.job])()
        return

    # get job
    job = JobFactory.create(
        class_name=args.job,
        engine=engine,
        slug=args.slug,
        uid=args.uid,
        party_type=args.party_type,
        state=args.state,
        election=args.election,
        election_type=args.election_type,
    )

   # pass to orchestrator
    handler = JobHandler(
        extractor=extractor,
        raw_repository=raw_repository,
        job=job,
    )

    # send orchestrator
    handler.handle()


if __name__ == "__main__":
    main()