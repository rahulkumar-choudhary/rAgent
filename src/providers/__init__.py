from src.config import Config
from src.providers.base import BaseChatProvider
from src.providers.gemini import GeminiProvider

def get_chat_provider() -> BaseChatProvider:
    """
    Factory mechanism to switch providers cleanly.
    To add ChatGPT / Claude / Ollama later, just create their provider files
    and map their initializations into this block.
    """
    provider_type = Config.ACTIVE_PROVIDER

    if provider_type == "gemini":
        return GeminiProvider()
        
    elif provider_type == "openai":
        # Placeholder for future instantiation:
        # from src.providers.openai import OpenAIProvider
        # return OpenAIProvider()
        raise NotImplementedError("OpenAI provider integration is coming soon!")
        
    elif provider_type == "claude":
        raise NotImplementedError("Claude provider integration is coming soon!")
        
    elif provider_type == "ollama":
        raise NotImplementedError("Ollama local provider integration is coming soon!")
        
    else:
        raise ValueError(f"Unknown or unsupported chat provider: '{provider_type}'")