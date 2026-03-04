import anthropic


class AnthropicProvider:
    def __init__(self, model: str = "claude-haiku-4-5-20251001"):
        self.model = model
        self.client = anthropic.Anthropic()

    def chat(self, messages: list[dict], system: str = "", **kwargs) -> str:
        # Filter out any role='system' messages — Anthropic takes system as a separate param
        filtered = [m for m in messages if m.get("role") != "system"]

        response = self.client.messages.create(
            model=self.model,
            system=system,
            messages=filtered,
            max_tokens=kwargs.pop("max_tokens", 1024),
            **kwargs
        )
        return response.content[0].text
