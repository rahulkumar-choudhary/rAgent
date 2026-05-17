import os
import sys
from dotenv import load_dotenv

load_dotenv()

class Config:
    ACTIVE_PROVIDER = os.getenv("ACTIVE_PROVIDER", "gemini").lower()
    
    # Gemini
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    GEMINI_MODEL = "gemini-2.5-flash"
    
    # OpenAI (Future)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = "gpt-4o-mini"
    
    # Claude (Future)
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    CLAUDE_MODEL = "claude-3-5-sonnet"
    
    # Ollama (Future)
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = "phi4-mini"

    # Global Retries config
    MAX_RETRIES = 5
    INITIAL_DELAY = 2