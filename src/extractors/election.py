import time

import requests
from extractors.base import BaseExtractor

class ApiExtractor(BaseExtractor):
    """
    Generic extractor for the Election API.
    """

    def __init__(
        self,
        token: str,
        base_url: str,
        request_delay: float = 0.2,
        max_retries: int = 3,
        backoff_seconds: float = 1.0,
    ):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {token}"
        }
        self.request_delay = request_delay
        self.max_retries = max_retries
        self.backoff_seconds = backoff_seconds

    def fetch(self, endpoint: str, params: dict | None = None) -> dict:
        for attempt in range(1, self.max_retries + 1):
            response = requests.get(
                url=f"{self.base_url}{endpoint}",
                headers=self.headers,
                params=params,
                timeout=30,
            )

            transient = response.status_code == 429 or response.status_code >= 500
            if transient and attempt < self.max_retries:
                time.sleep(self.backoff_seconds * attempt)
                continue

            try:
                response.raise_for_status()
            except requests.HTTPError:
                try:
                    print("API Error:")
                    print(response.json())
                except Exception:
                    print(response.text)

                raise

            time.sleep(self.request_delay)
            return response.json()
