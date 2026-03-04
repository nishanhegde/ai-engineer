from .openai_provider import OpenAIProvider
from .anthropic_provider import AnthropicProvider
from .base import LLMProvider

PROVIDERS = {
    "openai": OpenAIProvider,
    "anthropic": AnthropicProvider,
}


def get_provider(name: str) -> LLMProvider:
    try:
        return PROVIDERS[name.lower()]()
    except KeyError:
        valid = ", ".join(PROVIDERS.keys())
        raise KeyError(f"Unknown provider '{name}'. Valid options: {valid}")
