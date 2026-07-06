from abc import ABC, abstractmethod


class BaseApiJob(ABC):
    endpoint = ""

    def __init__(self, transformer, repository):
        self.transformer = transformer
        self.repository = repository

    @abstractmethod
    def params(self):
        pass