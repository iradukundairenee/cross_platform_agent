from abc import ABC, abstractmethod

class BaseAgent(ABC):
    @abstractmethod
    def send_email(self, to: str, subject: str, body: str) -> None:
        """Send an email through the provider UI."""
        pass
