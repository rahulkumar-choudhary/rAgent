from abc import ABC, abstractmethod

class BaseChatProvider(ABC):
    
    @abstractmethod
    def initialize_chat(self) -> None:
        """Initializes the model context and starts a conversation/chat history tracking."""
        pass

    @abstractmethod
    def send_message(self, user_text: str) -> str:
        """Sends user prompt to the provider and returns the string response."""
        pass
    
    @property
    @abstractmethod
    def model_name(self) -> str:
        """Returns active model identifier for visual headers."""
        pass