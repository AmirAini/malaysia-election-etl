import json

from sqlalchemy import text

class RawElectionRepository:
    """
    Save raw data to db before processing
    """
    
    def __init__(self, engine):
        self.engine = engine
    
    def save(self, data, endpoint,state=None):
        with self.engine.begin() as conn:
            conn.execute(
                text("""
                    INSERT INTO raw_election_data
                    (source, endpoint, state, payload)
                    VALUES
                    (:source, :endpoint, :state, CAST(:payload AS JSONB))
                """),
                {
                    "source": "Election API",
                    "endpoint": endpoint,
                    "state":state,
                    "payload": json.dumps(data),
                },
            )


class JobHandler:
    """
    Controls the ETL flow
    """

    def __init__(self, extractor, raw_repository, job):
        self.extractor = extractor
        self.raw_repository = raw_repository
        self.job = job

    def handle(self):
        endpoint = self.job.endpoint
        params = self.job.params()

        # calls extractor
        raw_data = self.extractor.fetch(
            endpoint,
            params
        )

        # saves raw json
        self.raw_repository.save(
            raw_data, 
            endpoint,
            params.get('state')
        )

        # transform/clean data
        cleaned_data = self.job.transformer.transform(raw_data)

        # store (delete-before-insert, keyed on stable identifiers in params)
        self.job.repository.bulk_insert(cleaned_data, context=params)
        
