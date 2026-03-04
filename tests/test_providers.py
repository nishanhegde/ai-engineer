from unittest.mock import patch, MagicMock
from providers.openai_provider import OpenAIProvider
from providers.anthropic_provider import AnthropicProvider
from providers.factory import get_provider


@patch("providers.openai_provider.OpenAI")
def test_openai_provider_returns_string(mock_openai):
    # Set up mock response
    mock_client = MagicMock()
    mock_openai.return_value = mock_client
    mock_client.chat.completions.create.return_value.choices[0].message.content = "Hello!"

    provider = OpenAIProvider()
    result = provider.chat([{"role": "user", "content": "Hi"}])

    assert isinstance(result, str)
    assert result == "Hello!"


@patch("providers.anthropic_provider.anthropic.Anthropic")
def test_anthropic_provider_returns_string(mock_anthropic):
    # Set up mock response
    mock_client = MagicMock()
    mock_anthropic.return_value = mock_client
    mock_client.messages.create.return_value.content[0].text = "Hello from Claude!"

    provider = AnthropicProvider()
    result = provider.chat([{"role": "user", "content": "Hi"}])

    assert isinstance(result, str)
    assert result == "Hello from Claude!"


@patch("providers.anthropic_provider.anthropic.Anthropic")
def test_anthropic_filters_system_messages(mock_anthropic):
    mock_client = MagicMock()
    mock_anthropic.return_value = mock_client
    mock_client.messages.create.return_value.content[0].text = "Hi"

    provider = AnthropicProvider()
    provider.chat([{"role": "system", "content": "Be helpful"}, {"role": "user", "content": "Hi"}])

    call_args = mock_client.messages.create.call_args
    messages_sent = call_args.kwargs["messages"]
    assert all(m["role"] != "system" for m in messages_sent)


def test_factory_invalid_provider():
    try:
        get_provider("invalid")
        assert False, "Should have raised KeyError"
    except KeyError as e:
        assert "invalid" in str(e)
