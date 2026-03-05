from typing import Literal
from pydantic import BaseModel, field_validator


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]  # was str — now strictly validated
    content: str


class ChatRequest(BaseModel):
    provider: str
    messages: list[ChatMessage]
    temperature: float = 0.7
    max_tokens: int = 1000

    @field_validator("temperature")
    @classmethod
    def check_temperature(cls, v: float) -> float:
        if not (0 <= v <= 2):
            raise ValueError("temperature must be between 0 and 2")
        return v

    @field_validator("messages")
    @classmethod
    def check_messages_not_empty(cls, v: list) -> list:
        if not v:
            raise ValueError("messages list cannot be empty")
        return v


class ChatResponse(BaseModel):
    content: str
    model: str
    usage: dict
    provider: str


class ProviderConfig(BaseModel):
    name: str
    api_key: str
    model: str
    timeout: int = 30
