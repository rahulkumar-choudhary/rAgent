import time
from google import genai
from google.genai.errors import APIError
from src.config import Config
from src.providers.base import BaseChatProvider

class GeminiProvider(BaseChatProvider):
    def __init__(self):
        if not Config.GOOGLE_API_KEY:
            raise ValueError("Missing GOOGLE_API_KEY in configurations.")
        self.client = genai.Client(api_key=Config.GOOGLE_API_KEY)
        self._model_name = Config.GEMINI_MODEL
        self.chat_session = None

    def initialize_chat(self) -> None:
        # Initializing the internal state tracker of Gemini SDK
        self.chat_session = self.client.chats.create(model=self._model_name)

    def send_message(self, user_text: str) -> str:
        if not self.chat_session:
            self.initialize_chat()
            
        delay = Config.INITIAL_DELAY
        for attempt in range(Config.MAX_RETRIES):
            try:
                response = self.chat_session.send_message(user_text)
                return response.text
            except APIError as e:
                if e.code == 429:
                    print(f"\n[Gemini Retry]: Rate limit hit. Retrying in {delay}s...")
                    time.sleep(delay)
                    delay *= 2
                else:
                    raise e
                    
        raise Exception("Gemini execution failed due to continuous rate limits.")

    @property
    def model_name(self) -> str:
        return f"Gemini ({self._model_name})"