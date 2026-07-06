from abc import ABC, abstractmethod

class BaseExtractor(ABC):
    """
    Base abstract class to help with different types of extractions:
    API, CSV, DB, etc. 
    Now only API
    """

    @abstractmethod
    def fetch(self) -> list[dict]:
        pass