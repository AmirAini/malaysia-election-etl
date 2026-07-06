# Malaysia Election ETL

ETL pipeline that pulls Malaysian election data from api.electiondata.my
into a local Postgres database.

## Setup
1. `uv sync`
2. Copy `src/.env.example` to `src/.env` and fill in your API token + DB creds
3. `cd src && alembic upgrade head`

## Usage
Run from inside `src/`:

    python main.py seat-results --slug p001-padang-besar-perlis
    python main.py candidate-results --uid CMVBA
    python main.py party-results --uid 046-AMANAH
    python main.py election-seat --state Malaysia --election GE-15
    python main.py election-party --state Malaysia --election GE-15
    python main.py election-stats --state Malaysia --election GE-15

## Bulk sync
    python main.py sync-all-seats
    python main.py sync-all-candidates
    python main.py sync-all-parties
    python main.py sync-all-elections
    python main.py sync-all      # runs all four (~16,900 API calls, expect a long run)