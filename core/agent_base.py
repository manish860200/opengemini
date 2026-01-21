from abc import ABC, abstractmethod

class Agent(ABC):
    @abstractmethod
    def run(self, context: dict) -> dict:
        pass
