import os
from dotenv import load_dotenv
from dataclasses import dataclass

load_dotenv()

@dataclass(frozen=True)
class Settings():
    ELECTION_API_BASE_URL: str
    ELECTION_API_TOKEN: str

# instantiate with values
settings = Settings(
    ELECTION_API_BASE_URL=os.getenv("ELECTION_API_BASE_URL", ""),
    ELECTION_API_TOKEN=os.getenv("ELECTION_API_TOKEN", ""),
)