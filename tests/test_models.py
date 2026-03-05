import pytest
from pydantic import ValidationError
from models import ChatMessage, ChatRequest, ChatResponse, ProviderConfig


# --- ChatMessage ---

def test_valid_chat_message():
    msg = ChatMessage(role="user", content="Hello")
    assert msg.role == "user"
    assert msg.content == "Hello"

def test_invalid_role_raises():
    with pytest.raises(ValidationError):
        ChatMessage(role="robot", content="Hello")


# --- ChatRequest ---

def test_valid_chat_request():
    req = ChatRequest(
        provider="openai",
        messages=[ChatMessage(role="user", content="Hi")]
    )
    assert req.temperature == 0.7  # default

def test_temperature_too_high_raises():
    with pytest.raises(ValidationError):
        ChatRequest(
            provider="openai",
            messages=[ChatMessage(role="user", content="Hi")],
            temperature=5.0
        )

def test_temperature_too_low_raises():
    with pytest.raises(ValidationError):
        ChatRequest(
            provider="openai",
            messages=[ChatMessage(role="user", content="Hi")],
            temperature=-1.0
        )

def test_empty_messages_raises():
    with pytest.raises(ValidationError):
        ChatRequest(provider="openai", messages=[])


# --- ChatResponse ---

def test_valid_chat_response():
    res = ChatResponse(
        content="Hello!",
        model="gpt-4o-mini",
        usage={"input_tokens": 10, "output_tokens": 5},
        provider="openai"
    )
    assert res.content == "Hello!"


# --- ProviderConfig ---

def test_valid_provider_config():
    cfg = ProviderConfig(name="openai", api_key="sk-test", model="gpt-4o-mini")
    assert cfg.timeout == 30  # default
